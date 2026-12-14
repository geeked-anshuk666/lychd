#!/usr/bin/env python3
"""Build the local code atlas: a symbol graph of the Python code in this repo.

Standard library only. Run from anywhere:  python code-atlas/tools/build_atlas.py

Nodes:  module, class, function, method, var (module/class variable), field
        (class attribute, including self.x assigned in methods), param, local, external.
Edges:  contains, imports, inherits, calls, instantiates, reads, writes,
        decorated_by, annotated_as.
Resolution is static and best effort (no code is executed). Names that cannot be
resolved from imports, declarations or simple type hints are left out, not guessed.
"""

from __future__ import annotations

import ast
import builtins
import json
import subprocess
import sys
from collections import Counter, defaultdict
from pathlib import Path

ATLAS = Path(__file__).resolve().parents[1]
REPO = ATLAS.parent
OUT = ATLAS / "generated"
# (directory to scan, root used to compute dotted module names)
SOURCES = [(REPO / "src/backend", REPO / "src/backend"), (REPO / "e2e", REPO)]
BUILTINS = set(dir(builtins))
INTERNAL_ROOTS = {"lychd", "tests", "e2e"}


class Graph:
    def __init__(self) -> None:
        self.nodes: dict[str, dict] = {}
        self.edges: Counter = Counter()

    def add_node(self, nid: str, kind: str, name: str, **extra) -> dict:
        if nid not in self.nodes:
            self.nodes[nid] = dict(id=nid, kind=kind, name=name, **extra)
        return self.nodes[nid]

    def edge(self, src: str, dst: str, kind: str, lazy: bool = False) -> None:
        if src != dst:
            self.edges[(src, dst, kind, lazy)] += 1


G = Graph()


def first_line(doc: str | None) -> str:
    return (doc or "").strip().split("\n")[0].strip()


class Module:
    def __init__(self, path: Path, root: Path) -> None:
        self.path = path
        parts = list(path.relative_to(root).with_suffix("").parts)
        self.is_pkg = parts[-1] == "__init__"
        if self.is_pkg:
            parts.pop()
        self.name = ".".join(parts)
        self.rel = path.relative_to(REPO).as_posix()
        self.text = path.read_text(encoding="utf-8")
        self.tree = ast.parse(self.text, filename=str(path))
        self.imports: dict[str, str] = {}  # local name -> dotted target
        self.top: dict[str, str] = {}  # module-level name -> node id
        self.package = self.name if self.is_pkg else self.name.rpartition(".")[0]


MODULES: dict[str, Module] = {}
CLASS_BASES: dict[str, list] = {}
CLASS_MODULE: dict[str, Module] = {}
FIELD_TYPE_EXPR: dict[str, tuple] = {}
CLASS_MEMBERS: dict[str, dict[str, str]] = defaultdict(dict)
FUNC_NODES: list = []  # (id, ast node, module, class id)


def sig_of(fn) -> str:
    try:
        ret = f" -> {ast.unparse(fn.returns)}" if fn.returns else ""
        return f"({ast.unparse(fn.args)}){ret}"
    except Exception:  # noqa: BLE001
        return "(...)"


def import_base(node: ast.ImportFrom, mod: Module) -> str:
    base = node.module or ""
    if node.level:
        pkg = mod.package.split(".") if mod.package else []
        pkg = pkg[: len(pkg) - (node.level - 1)] if node.level > 1 else pkg
        base = ".".join([*pkg, base] if base else pkg)
    return base


# ------------------------------------------------------------------ pass 1: declarations
def collect_imports(mod: Module) -> None:
    for node in ast.walk(mod.tree):
        if isinstance(node, ast.Import):
            for a in node.names:
                mod.imports[a.asname or a.name.split(".")[0]] = a.name if a.asname else a.name.split(".")[0]
        elif isinstance(node, ast.ImportFrom):
            base = import_base(node, mod)
            for a in node.names:
                if a.name != "*":
                    mod.imports[a.asname or a.name] = f"{base}.{a.name}" if base else a.name


def iter_scope(node):
    """Yield node and descendants, yielding (but not entering) nested function/class definitions."""
    yield node
    if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
        return
    for child in ast.iter_child_nodes(node):
        yield from iter_scope(child)


def declare_targets(targets, scope_id, mod, kind, cls_id=None) -> None:
    for t in targets:
        if isinstance(t, ast.Name):
            nid = f"{scope_id}.{t.id}"
            G.add_node(nid, kind, t.id, file=mod.rel, line=t.lineno, parent=scope_id)
            G.edge(scope_id, nid, "contains")
            if kind == "var":
                mod.top[t.id] = nid
            if kind == "field" and cls_id:
                CLASS_MEMBERS[cls_id][t.id] = nid
        elif isinstance(t, (ast.Tuple, ast.List)):
            declare_targets(t.elts, scope_id, mod, kind, cls_id)


def declare_body(body, scope_id, mod, cls_id=None, in_func=False) -> None:
    for st in body:
        if isinstance(st, (ast.FunctionDef, ast.AsyncFunctionDef)):
            fid = f"{scope_id}.{st.name}"
            G.add_node(fid, "method" if cls_id else "function", st.name, file=mod.rel, line=st.lineno,
                       end=st.end_lineno, sig=sig_of(st), doc=first_line(ast.get_docstring(st)), parent=scope_id,
                       is_async=isinstance(st, ast.AsyncFunctionDef))
            G.edge(scope_id, fid, "contains")
            if cls_id:
                CLASS_MEMBERS[cls_id][st.name] = fid
            elif not in_func:
                mod.top[st.name] = fid
            FUNC_NODES.append((fid, st, mod, cls_id))
            a = st.args
            for arg in [*a.posonlyargs, *a.args, *a.kwonlyargs, a.vararg, a.kwarg]:
                if arg is not None and arg.arg not in {"self", "cls"}:
                    pid = f"{fid}::{arg.arg}"
                    G.add_node(pid, "param", arg.arg, file=mod.rel, line=arg.lineno, parent=fid,
                               annotation=ast.unparse(arg.annotation) if arg.annotation else "")
                    G.edge(fid, pid, "contains")
            declare_locals(st.body, fid, mod, cls_id)
        elif isinstance(st, ast.ClassDef):
            cid = f"{scope_id}.{st.name}"
            G.add_node(cid, "class", st.name, file=mod.rel, line=st.lineno, end=st.end_lineno,
                       doc=first_line(ast.get_docstring(st)), parent=scope_id, bases=[ast.unparse(b) for b in st.bases])
            G.edge(scope_id, cid, "contains")
            if not in_func and not cls_id:
                mod.top[st.name] = cid
            CLASS_BASES[cid] = list(st.bases)
            CLASS_MODULE[cid] = mod
            declare_body(st.body, cid, mod, cid, in_func)
        elif isinstance(st, ast.AnnAssign) and isinstance(st.target, ast.Name) and (cls_id or not in_func):
            kind = "field" if cls_id else "var"
            declare_targets([st.target], scope_id, mod, kind, cls_id)
            nid = f"{scope_id}.{st.target.id}"
            G.nodes[nid]["annotation"] = ast.unparse(st.annotation)
            FIELD_TYPE_EXPR[nid] = (st.annotation, mod)
        elif isinstance(st, ast.Assign) and (cls_id or not in_func):
            declare_targets(st.targets, scope_id, mod, "field" if cls_id else "var", cls_id)
        elif isinstance(st, (ast.If, ast.Try, ast.With)) and not in_func:
            for blk in ("body", "orelse", "finalbody"):
                declare_body(getattr(st, blk, []) or [], scope_id, mod, cls_id, in_func)
            for h in getattr(st, "handlers", []):
                declare_body(h.body, scope_id, mod, cls_id, in_func)


def declare_locals(body, fid, mod, cls_id) -> None:
    """Locals, nested defs/classes, and self.x fields assigned inside one function."""
    for st in body:
        for node in iter_scope(st):
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                declare_body([node], fid, mod, None, in_func=True)
            elif isinstance(node, ast.Name) and isinstance(node.ctx, ast.Store):
                nid = f"{fid}::{node.id}"
                if nid not in G.nodes:
                    G.add_node(nid, "local", node.id, file=mod.rel, line=node.lineno, parent=fid)
                    G.edge(fid, nid, "contains")
            elif (cls_id and isinstance(node, ast.Attribute) and isinstance(node.ctx, ast.Store)
                  and isinstance(node.value, ast.Name) and node.value.id == "self"):
                nid = f"{cls_id}.{node.attr}"
                if nid not in G.nodes:
                    G.add_node(nid, "field", node.attr, file=mod.rel, line=node.lineno, parent=cls_id, via="self")
                    G.edge(cls_id, nid, "contains")
                    CLASS_MEMBERS[cls_id][node.attr] = nid


# ------------------------------------------------------------------ resolution
def class_lookup(cid: str, attr: str, seen=None) -> str | None:
    seen = seen or set()
    if cid in seen:
        return None
    seen.add(cid)
    if attr in CLASS_MEMBERS.get(cid, {}):
        return CLASS_MEMBERS[cid][attr]
    mod = CLASS_MODULE.get(cid)
    for b in CLASS_BASES.get(cid, []):
        t = resolve_chain(b, mod, {}, None)[0] if mod else None
        if t and G.nodes.get(t, {}).get("kind") == "class":
            found = class_lookup(t, attr, seen)
            if found:
                return found
    return None


def ext_node(dotted: str) -> str:
    nid = f"ext:{dotted}"
    G.add_node(nid, "external", dotted, package=dotted.split(".")[0])
    return nid


def ann_class(expr, mod: Module) -> str | None:
    if expr is None:
        return None
    if isinstance(expr, ast.Constant) and isinstance(expr.value, str):
        try:
            expr = ast.parse(expr.value, mode="eval").body
        except SyntaxError:
            return None
    if isinstance(expr, ast.BinOp) and isinstance(expr.op, ast.BitOr):
        return ann_class(expr.left, mod) or ann_class(expr.right, mod)
    if isinstance(expr, ast.Subscript):
        if ast.unparse(expr.value).split(".")[-1] in {"Annotated", "Optional"}:
            inner = expr.slice
            return ann_class(inner.elts[0] if isinstance(inner, ast.Tuple) else inner, mod)
        return None
    if isinstance(expr, (ast.Name, ast.Attribute)):
        t, _ = resolve_chain(expr, mod, {}, None)
        if t and G.nodes.get(t, {}).get("kind") == "class":
            return t
    return None


def resolve_chain(expr, mod: Module, types: dict, cls_id, fid=None):
    """Resolve a Name/Attribute chain to (deepest known node id | None, unresolved_rest)."""
    chain: list[str] = []
    cur = expr
    while isinstance(cur, ast.Attribute):
        chain.append(cur.attr)
        cur = cur.value
    if not isinstance(cur, ast.Name):
        return None, True
    chain.reverse()
    name = cur.id
    cur_id = cur_type = ext = None
    parent = G.nodes.get(fid, {}).get("parent") if fid else None
    if name in {"self", "cls"} and cls_id:
        cur_type = cls_id
    elif fid and f"{fid}::{name}" in G.nodes:
        cur_id, cur_type = f"{fid}::{name}", types.get(name)
    elif parent and G.nodes.get(f"{parent}.{name}", {}).get("kind") in {"function", "class"}:
        cur_id = f"{parent}.{name}"
    elif fid and G.nodes.get(f"{fid}.{name}", {}).get("kind") in {"function", "class"}:
        cur_id = f"{fid}.{name}"
    elif name in mod.top:
        cur_id = mod.top[name]
    elif name in mod.imports:
        target = mod.imports[name]
        if target in G.nodes:
            cur_id = target
        else:
            ext = target
    elif name in BUILTINS:
        return None, False
    else:
        return None, True
    if cur_id and G.nodes[cur_id]["kind"] == "class":
        cur_type = cur_id
    last = cur_id
    for attr in chain:
        if ext is not None:
            ext = f"{ext}.{attr}"
            if ext in G.nodes:
                last = cur_id = ext
                cur_type = ext if G.nodes[ext]["kind"] == "class" else None
                ext = None
            continue
        if cur_id and G.nodes[cur_id]["kind"] == "module":
            nxt = f"{cur_id}.{attr}"
            if nxt in G.nodes:
                last = cur_id = nxt
                cur_type = nxt if G.nodes[nxt]["kind"] == "class" else None
                continue
            return last, True
        if cur_type:
            member = class_lookup(cur_type, attr)
            if not member:
                return last, True
            last = cur_id = member
            cur_type = None
            if member in FIELD_TYPE_EXPR:
                e, m = FIELD_TYPE_EXPR[member]
                cur_type = ann_class(e, m)
            continue
        return last, True
    if ext is not None:
        return ext_node(ext), False
    return last, False


# ------------------------------------------------------------------ pass 2: edges
class EdgeVisitor(ast.NodeVisitor):
    def __init__(self, src, mod, cls_id, fid, types):
        self.src, self.mod, self.cls_id, self.fid, self.types = src, mod, cls_id, fid, types

    def resolve(self, expr):
        return resolve_chain(expr, self.mod, self.types, self.cls_id, self.fid)[0]

    def visit_Call(self, node: ast.Call) -> None:
        t = self.resolve(node.func)
        if t and G.nodes[t]["kind"] not in {"local", "param"}:
            G.edge(self.src, t, "instantiates" if G.nodes[t]["kind"] == "class" else "calls")
        base = node.func
        while isinstance(base, ast.Attribute):
            base = base.value
        if not isinstance(base, ast.Name):
            self.visit(base)
        for a in node.args:
            self.visit(a)
        for k in node.keywords:
            self.visit(k.value)

    def _ref(self, node, store: bool) -> None:
        t = self.resolve(node)
        if not t:
            return
        kind = G.nodes[t]["kind"]
        if kind in {"var", "field"}:
            G.edge(self.src, t, "writes" if store else "reads")
        elif kind in {"function", "method", "class", "external"}:
            G.edge(self.src, t, "reads")

    def visit_Attribute(self, node: ast.Attribute) -> None:
        base = node
        while isinstance(base, ast.Attribute):
            base = base.value
        if isinstance(base, ast.Name):
            self._ref(node, isinstance(node.ctx, ast.Store))
        else:
            self.visit(base)

    def visit_Name(self, node: ast.Name) -> None:
        if isinstance(node.ctx, ast.Load):
            self._ref(node, False)

    def visit_FunctionDef(self, node) -> None:  # nested scopes are linked on their own
        pass

    visit_AsyncFunctionDef = visit_FunctionDef
    visit_ClassDef = visit_FunctionDef


def infer_types(fn, mod: Module, cls_id) -> dict[str, str]:
    types: dict[str, str] = {}
    for a in [*fn.args.posonlyargs, *fn.args.args, *fn.args.kwonlyargs]:
        c = ann_class(a.annotation, mod)
        if c:
            types[a.arg] = c
    for st in fn.body:
        for n in iter_scope(st):
            if isinstance(n, ast.Assign) and isinstance(n.value, ast.Call):
                t, _ = resolve_chain(n.value.func, mod, types, cls_id, None)
                if t and G.nodes.get(t, {}).get("kind") == "class":
                    for tg in n.targets:
                        if isinstance(tg, ast.Name):
                            types[tg.id] = t
            elif isinstance(n, ast.AnnAssign) and isinstance(n.target, ast.Name):
                c = ann_class(n.annotation, mod)
                if c:
                    types[n.target.id] = c
    return types


def link_function(fid, fn, mod: Module, cls_id) -> None:
    types = infer_types(fn, mod, cls_id)
    for d in fn.decorator_list:
        t = resolve_chain(d.func if isinstance(d, ast.Call) else d, mod, types, cls_id, None)[0]
        if t:
            G.edge(fid, t, "decorated_by")
    for a in [*fn.args.posonlyargs, *fn.args.args, *fn.args.kwonlyargs]:
        c = ann_class(a.annotation, mod)
        if c:
            G.edge(f"{fid}::{a.arg}", c, "annotated_as")
    ret = ann_class(fn.returns, mod)
    if ret:
        G.edge(fid, ret, "annotated_as")
    v = EdgeVisitor(fid, mod, cls_id, fid, types)
    for d in [*fn.args.defaults, *[k for k in fn.args.kw_defaults if k]]:
        v.visit(d)
    for st in fn.body:
        v.visit(st)


def link_class(st: ast.ClassDef, cid: str, mod: Module) -> None:
    for b in st.bases:
        t = resolve_chain(b, mod, {}, None)[0]
        if t:
            G.edge(cid, t, "inherits")
    for d in st.decorator_list:
        t = resolve_chain(d.func if isinstance(d, ast.Call) else d, mod, {}, None)[0]
        if t:
            G.edge(cid, t, "decorated_by")
    v = EdgeVisitor(cid, mod, cid, None, {})
    for item in st.body:
        if isinstance(item, ast.ClassDef):
            link_class(item, f"{cid}.{item.name}", mod)
        elif not isinstance(item, (ast.FunctionDef, ast.AsyncFunctionDef)):
            v.visit(item)
        if isinstance(item, ast.AnnAssign) and isinstance(item.target, ast.Name):
            c = ann_class(item.annotation, mod)
            if c:
                G.edge(f"{cid}.{item.target.id}", c, "annotated_as")


def link_imports(mod: Module) -> None:
    """Module -> imported module/symbol edges. lazy = not executed at import time."""

    def walk(nodes, lazy):
        for st in nodes:
            if isinstance(st, (ast.Import, ast.ImportFrom)):
                yield st, lazy
            elif isinstance(st, (ast.FunctionDef, ast.AsyncFunctionDef)):
                yield from walk(st.body, True)
            elif isinstance(st, ast.If):
                tc = "TYPE_CHECKING" in ast.unparse(st.test)
                yield from walk(st.body, lazy or tc)
                yield from walk(st.orelse, lazy)
            else:
                for field in ("body", "orelse", "finalbody"):
                    yield from walk(getattr(st, field, []) or [], lazy)
                for h in getattr(st, "handlers", []):
                    yield from walk(h.body, lazy)

    for st, lazy in walk(mod.tree.body, False):
        if isinstance(st, ast.Import):
            targets = [a.name for a in st.names]
        else:
            base = import_base(st, mod)
            targets = [base] + [f"{base}.{a.name}" for a in st.names if a.name != "*"]
        for t in targets:
            if t in G.nodes:
                G.edge(mod.name, t, "imports", lazy)
                n = t
                while G.nodes[n]["kind"] != "module":
                    n = G.nodes[n]["parent"]
                if n != t:
                    G.edge(mod.name, n, "imports", lazy)
            else:
                top = t.split(".")[0]
                if top and top not in INTERNAL_ROOTS and top != "__future__":
                    G.edge(mod.name, ext_node(top), "imports", lazy)


# ------------------------------------------------------------------ driver
def load() -> None:
    skip = {"__pycache__", ".venv", "node_modules", ".git"}
    for base, root in SOURCES:
        if not base.exists():
            continue
        for p in sorted(base.rglob("*.py")):
            if skip & set(p.parts):
                continue
            try:
                m = Module(p, root)
            except (SyntaxError, UnicodeDecodeError) as e:
                print(f"skip {p}: {e}", file=sys.stderr)
                continue
            MODULES[m.name] = m
            is_test = m.name.startswith(("tests", "e2e")) or ".tests" in f".{m.name}" or m.name.startswith("lychd.tests")
            G.add_node(m.name, "module", m.name.rpartition(".")[2] or m.name, file=m.rel, line=1,
                       doc=first_line(ast.get_docstring(m.tree)), is_pkg=m.is_pkg,
                       group="test" if is_test else "source", lines=len(m.text.splitlines()))
    for m in MODULES.values():
        collect_imports(m)
        declare_body(m.tree.body, m.name, m)
    for m in MODULES.values():
        link_imports(m)
        v = EdgeVisitor(m.name, m, None, None, {})
        for st in m.tree.body:
            if isinstance(st, ast.ClassDef):
                link_class(st, f"{m.name}.{st.name}", m)
            elif not isinstance(st, (ast.FunctionDef, ast.AsyncFunctionDef, ast.Import, ast.ImportFrom)):
                v.visit(st)
    for fid, fn, m, cls_id in FUNC_NODES:
        link_function(fid, fn, m, cls_id)


def git(*args: str) -> str:
    try:
        r = subprocess.run(["git", "-C", str(REPO), *args], capture_output=True, text=True, check=False)
        return r.stdout.strip()
    except OSError:
        return ""


def write_outputs() -> None:
    mods_dir = OUT / "modules"
    mods_dir.mkdir(parents=True, exist_ok=True)
    for old in mods_dir.glob("*.md"):
        old.unlink()
    edges = [dict(src=s, dst=d, kind=k, lazy=lz, count=c) for (s, d, k, lz), c in sorted(G.edges.items())]
    nodes = list(G.nodes.values())
    # Newest commit that touched the analysed code, so atlas-only commits do not change the outputs.
    commit = git("log", "-1", "--format=%h", "--", "src", "e2e", "pyproject.toml", "Makefile")
    branch = git("rev-parse", "--abbrev-ref", "HEAD")
    dirty = bool(git("status", "--porcelain", "--", "src", "e2e"))
    meta = dict(commit=commit, branch=branch, uncommitted_changes=dirty)
    (OUT / "graph.json").write_text(json.dumps(dict(meta=meta, nodes=nodes, edges=edges), indent=1), encoding="utf-8")

    out_e: dict[str, list] = defaultdict(list)
    in_e: dict[str, list] = defaultdict(list)
    for e in edges:
        out_e[e["src"]].append(e)
        in_e[e["dst"]].append(e)

    def label(nid: str) -> str:
        return f"`{nid.removeprefix('ext:')}`"

    def mod_of(nid: str) -> str | None:
        while nid in G.nodes and G.nodes[nid]["kind"] != "module":
            nid = G.nodes[nid].get("parent", "")
        return nid if nid in MODULES else None

    for m in MODULES.values():
        mn = G.nodes[m.name]
        L = [f"# `{m.name}`", "", f"File: `{m.rel}` ({mn['lines']} lines) · group: {mn['group']}", ""]
        if mn["doc"]:
            L += [f"> {mn['doc']}", ""]
        imps = sorted({e["dst"] for e in out_e[m.name] if e["kind"] == "imports"})
        internal = [d for d in imps if not d.startswith("ext:")]
        external = [d.removeprefix("ext:") for d in imps if d.startswith("ext:")]
        lazy = sorted({e["dst"] for e in out_e[m.name] if e["kind"] == "imports" and e["lazy"]})
        L += ["## Imports", "", "Internal: " + (", ".join(label(d) for d in internal) or "none"), "",
              "External packages: " + (", ".join(f"`{d}`" for d in external) or "none"), "",
              "Imported lazily (inside a function or `TYPE_CHECKING`): " + (", ".join(label(d) for d in lazy) or "none"), ""]
        used_by = sorted({mod_of(e["src"]) or e["src"] for e in in_e[m.name] if e["kind"] == "imports"})
        L += ["Imported by: " + (", ".join(label(u) for u in used_by) or "nobody"), ""]
        members = [n for n in nodes if n.get("file") == m.rel and n["kind"] in {"class", "function", "method", "var", "field"}]
        L += ["## Symbols", ""]
        for n in sorted(members, key=lambda x: x["line"]):
            nid = n["id"]
            head = {"class": "class", "function": "def", "method": "method", "var": "variable", "field": "field"}[n["kind"]]
            sig = n.get("sig", "") or (f": {n['annotation']}" if n.get("annotation") else "")
            if n["kind"] == "class" and n.get("bases"):
                sig = f"({', '.join(n['bases'])})"
            L += [f"### {head} `{n['name']}{sig}` · line {n['line']}", "", f"id: `{nid}`", ""]
            if n.get("doc"):
                L += [n["doc"], ""]
            groups = defaultdict(list)
            for e in out_e[nid]:
                if e["kind"] != "contains":
                    groups[e["kind"]].append(e["dst"])
            for k in ("inherits", "decorated_by", "instantiates", "calls", "reads", "writes", "annotated_as"):
                if groups[k]:
                    L.append(f"- {k.replace('_', ' ')}: " + ", ".join(label(d) for d in dict.fromkeys(groups[k])))
            rev = defaultdict(list)
            for e in in_e[nid]:
                if e["kind"] not in {"contains", "imports"}:
                    rev[e["kind"]].append(e["src"])
            for k, v in rev.items():
                L.append(f"- {k.replace('_', ' ')} by: " + ", ".join(label(s) for s in dict.fromkeys(v)))
            kids = [G.nodes[c["dst"]] for c in out_e[nid] if c["kind"] == "contains"]
            params = [k for k in kids if k["kind"] == "param"]
            locs = [k for k in kids if k["kind"] == "local"]
            if params:
                L.append("- parameters: " + ", ".join(f"`{p['name']}`" + (f" ({p['annotation']})" if p["annotation"] else "") for p in params))
            if locs:
                L.append("- local variables: " + ", ".join(f"`{x['name']}`" for x in locs))
            L.append("")
        rows = [(n["id"], e["dst"], e["kind"]) for n in members for e in out_e[n["id"]]
                if e["kind"] in {"calls", "instantiates", "inherits", "writes"} and not e["dst"].startswith("ext:")]
        if rows:
            ids: dict[str, str] = {}

            def mid(x: str) -> str:
                return ids.setdefault(x, f"n{len(ids)}")

            L += ["## Call graph (internal only, first 60 edges)", "", "```mermaid", "flowchart LR"]
            for s, d, k in rows[:60]:
                L.append(f'  {mid(s)}["{s.removeprefix(m.name + ".")}"] -->|{k}| {mid(d)}["{d.removeprefix("lychd.")}"]')
            L += ["```", ""]
        (mods_dir / f"{m.name or 'root'}.md").write_text("\n".join(L), encoding="utf-8")

    def pkg(nid: str) -> str:
        parts = nid.split(".")
        return ".".join(parts[:2]) if parts[0] == "lychd" else parts[0]

    agg: Counter = Counter()
    for e in edges:
        if e["kind"] == "imports" and G.nodes[e["dst"]]["kind"] == "module" and G.nodes[e["src"]]["kind"] == "module":
            a, b = pkg(mod_of(e["src"]) or e["src"]), pkg(mod_of(e["dst"]) or e["dst"])
            if a != b:
                agg[(a, b)] += 1
    degree: Counter = Counter()
    for e in edges:
        if e["kind"] != "contains":
            degree[e["src"]] += 1
            degree[e["dst"]] += 1
    kinds = Counter(n["kind"] for n in nodes)
    ekinds: Counter = Counter()
    for e in edges:
        ekinds[e["kind"]] += e["count"]
    O = ["# Code atlas overview", "",
         f"Generated from commit `{commit}` on `{branch}`" + (" (**with uncommitted changes**)" if dirty else ""), "",
         "## Counts", "", "Nodes: " + ", ".join(f"{k} {v}" for k, v in sorted(kinds.items())), "",
         "Edges: " + ", ".join(f"{k} {v}" for k, v in sorted(ekinds.items())), "",
         "## Package dependencies (imports between sub-packages)", "", "```mermaid", "flowchart LR"]
    for (a, b), c in sorted(agg.items()):
        O.append(f'  {a.replace(".", "_")}["{a}"] -->|{c}| {b.replace(".", "_")}["{b}"]')
    O += ["```", "", "## Most connected symbols (excluding `contains`)", "", "| symbol | kind | links |", "| --- | --- | --- |"]
    for nid, d in degree.most_common(25):
        O.append(f"| `{nid.removeprefix('ext:')}` | {G.nodes[nid]['kind']} | {d} |")
    ext: Counter = Counter()
    for e in edges:
        if e["kind"] == "imports" and e["dst"].startswith("ext:"):
            ext[e["dst"].removeprefix("ext:")] += 1
    O += ["", "## External packages used (number of importing modules)", "",
          ", ".join(f"`{k}` ({v})" for k, v in ext.most_common()), "",
          "## Modules", "", "| module | lines | doc |", "| --- | --- | --- |"]
    for m in sorted(MODULES):
        O.append(f"| [{m}](modules/{m}.md) | {G.nodes[m]['lines']} | {G.nodes[m]['doc']} |")
    (OUT / "overview.md").write_text("\n".join(O) + "\n", encoding="utf-8")

    rev_file = ATLAS / "narrative" / "REVIEWED_AT"
    reviewed = rev_file.read_text().strip() if rev_file.exists() else ""
    C = ["# Code changes since the narrative notes were reviewed", ""]
    if reviewed and git("cat-file", "-t", reviewed) == "commit":
        files = git("diff", "--name-only", reviewed, "--", "src", "e2e", "pyproject.toml", "Makefile").splitlines()
        C += [f"Narrative last reviewed at `{reviewed}`; atlas built at `{commit}`.", ""]
        C += [f"- `{f}`" for f in files] if files else ["No code changes. The notes in `narrative/` are current."]
        if files:
            C += ["", "Ask Claude to refresh `narrative/` for these files, then update `narrative/REVIEWED_AT`."]
    else:
        C += ["`narrative/REVIEWED_AT` is missing or names an unknown commit."]
    (OUT / "changes-since-review.md").write_text("\n".join(C) + "\n", encoding="utf-8")

    html = HTML.replace("__DATA__", json.dumps(dict(meta=meta, nodes=nodes, edges=edges)).replace("</", "<\\/"))
    (OUT / "graph.html").write_text(html, encoding="utf-8")
    print(f"atlas: {len(MODULES)} modules, {len(nodes)} nodes, {len(edges)} edges -> {OUT}")


HTML = r"""<!doctype html><meta charset="utf-8"><title>LychD code atlas</title>
<style>body{margin:0;font:13px sans-serif;display:flex;height:100vh}#side{width:300px;padding:8px;overflow:auto;border-right:1px solid #ccc}
#net{flex:1}label{display:block}input[type=text]{width:95%}#info{white-space:pre-wrap;margin-top:8px;border-top:1px solid #ccc;padding-top:6px;font-family:monospace;font-size:11px}</style>
<div id="side"><b>LychD code atlas</b><div id="meta"></div>
<p>Show symbols whose id starts with:<br><input id="prefix" type="text" value="lychd.server"><br>
(empty = everything, which is large)<br>
<label><input type="checkbox" id="nb" checked> include 1-hop neighbours</label></p>
<b>Node kinds</b><div id="nk"></div><b>Edge kinds</b><div id="ek"></div>
<button id="go">Redraw</button><div id="info">Click a node for details.</div></div><div id="net"></div>
<script src="https://unpkg.com/vis-network/standalone/umd/vis-network.min.js"></script>
<script>
const D=__DATA__;const NK=["module","class","function","method","var","field","param","local","external"];
const EK=["imports","calls","instantiates","inherits","reads","writes","decorated_by","annotated_as","contains"];
const col={module:"#4e79a7",class:"#f28e2b",function:"#59a14f",method:"#76b7b2",var:"#edc948",field:"#b07aa1",param:"#bab0ac",local:"#d7b5a6",external:"#999"};
const defN=new Set(["module","class","function","method","var","field","external"]),defE=new Set(["imports","calls","instantiates","inherits","reads","writes","decorated_by"]);
function box(id,list,def){document.getElementById(id).innerHTML=list.map(k=>`<label><input type=checkbox value=${k} ${def.has(k)?"checked":""}> ${k}</label>`).join("")}
box("nk",NK,defN);box("ek",EK,defE);
document.getElementById("meta").textContent=`commit ${D.meta.commit} (${D.meta.branch})`+(D.meta.uncommitted_changes?" +uncommitted":"");
const byId=Object.fromEntries(D.nodes.map(n=>[n.id,n]));
const checked=id=>new Set([...document.querySelectorAll(`#${id} input:checked`)].map(i=>i.value));
function draw(){const nk=checked("nk"),ek=checked("ek"),p=document.getElementById("prefix").value.trim(),nb=document.getElementById("nb").checked;
 const keep=new Set(D.nodes.filter(n=>nk.has(n.kind)&&(!p||n.id.startsWith(p))).map(n=>n.id));
 const es=D.edges.filter(e=>ek.has(e.kind));
 if(nb){const add=[];for(const e of es){if(keep.has(e.src)&&nk.has(byId[e.dst]?.kind))add.push(e.dst);else if(keep.has(e.dst)&&nk.has(byId[e.src]?.kind))add.push(e.src)}add.forEach(x=>keep.add(x))}
 const nodes=[...keep].map(id=>{const n=byId[id];return{id,label:n.name,color:col[n.kind],shape:n.kind=="module"?"box":"dot",size:n.kind=="class"?14:9,title:id}});
 const edges=es.filter(e=>keep.has(e.src)&&keep.has(e.dst)).map(e=>({from:e.src,to:e.dst,label:e.kind=="contains"?"":e.kind,arrows:"to",dashes:e.lazy,font:{size:8},color:e.kind=="contains"?"#ddd":undefined}));
 const net=new vis.Network(document.getElementById("net"),{nodes:new vis.DataSet(nodes),edges:new vis.DataSet(edges)},{physics:{barnesHut:{gravitationalConstant:-8000,springLength:120},stabilization:{iterations:250}},interaction:{hover:true}});
 net.on("click",ev=>{if(!ev.nodes.length)return;const n=byId[ev.nodes[0]];
  const o=D.edges.filter(e=>e.src==n.id&&e.kind!="contains").map(e=>`  -> ${e.kind} ${e.dst}`);
  const i=D.edges.filter(e=>e.dst==n.id&&e.kind!="contains").map(e=>`  <- ${e.kind} ${e.src}`);
  document.getElementById("info").textContent=`${n.kind} ${n.id}\n${n.file||""}:${n.line||""}\n${n.sig||""}\n${n.doc||""}\n\nOUT\n${o.join("\n")}\n\nIN\n${i.join("\n")}`})}
document.getElementById("go").onclick=draw;draw();
</script>"""

if __name__ == "__main__":
    load()
    write_outputs()

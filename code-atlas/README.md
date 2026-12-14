# code-atlas: local-only notes and graph for the LychD code

This folder lives on its own branch, `code-atlas`, in your fork (`origin` = `geeked-anshuk666/lychd`). Do **not** open pull requests from that branch: they would carry this folder into the team's repo. Your PR branches should come from `dev`.

The atlas records the newest commit that touched `src/`, `e2e/`, `pyproject.toml` or `Makefile`, so committing only atlas files does not change the generated output.

**To refresh it after upstream changes:** `git fetch upstream`, check out `code-atlas`, `git merge upstream/dev` (the paths do not overlap, so there are no conflicts), then commit the regenerated `generated/` files and push.

## What is in here

| Path | What | Updated by |
| --- | --- | --- |
| `narrative/` | Hand-written explanations: concepts, a tour of the code, how the pieces connect. | Claude, when you ask (see "Keeping it current") |
| `generated/overview.md` | Counts, package dependency diagram, most-connected symbols, external packages, module index. | Script, automatically |
| `generated/modules/<module>.md` | One page per Python file: imports, imported-by, every class / function / method / variable / field with its signature, docstring summary, what it calls, reads, writes and who uses it, parameters, local variables, and a small call diagram. | Script, automatically |
| `generated/graph.json` | The full graph (nodes and edges) as data. | Script, automatically |
| `generated/graph.html` | Interactive graph you open in a browser (filter by module prefix, node kind, edge kind; click a node for details). Needs internet once to load the `vis-network` script from unpkg. | Script, automatically |
| `generated/changes-since-review.md` | Files changed since the narrative notes were last reviewed. | Script, automatically |
| `tools/build_atlas.py` | The generator. Python standard library only. | You / Claude |
| `refresh.cmd` | Double-click or run to rebuild now. | n/a |

Start with `narrative/01-concepts.md`, then `narrative/02-code-tour.md`, then browse `generated/modules/`.

## How the graph is built

`build_atlas.py` parses every `.py` file under `src/backend` and `e2e` with Python's `ast` module. It does not run any code. It creates:

- **Nodes:** module, class, function, method, var (module or class variable), field (class attribute, including `self.x` set in methods), param, local variable, external (a third-party package or name).
- **Edges:** `contains` (module → class → method → param/local), `imports` (dashed in the HTML = lazy, i.e. inside a function or under `TYPE_CHECKING`), `inherits`, `calls`, `instantiates`, `reads`, `writes`, `decorated_by`, `annotated_as`.

Name resolution follows imports, same-module declarations, `self`, parameter type hints, `x = SomeClass(...)` assignments and annotated class fields (so `settings.server.database` resolves down to the `database` field). It is static and best effort:

- Calls on objects whose type cannot be worked out from hints (for example the result of an arbitrary function call) are not linked.
- Dynamic behaviour is invisible: decorators that register routes, dependency injection by name, Pydantic validators invoked by the framework, and string-based lookups.
- Calls into third-party libraries are recorded against `ext:<dotted name>` when the import is known, not followed further.
- The Svelte/TypeScript client in `src/clients/web` is not included.

## Keeping it current

| Event | What happens |
| --- | --- |
| `git commit`, `git pull` / `git merge`, `git checkout` / `git switch`, `git rebase` | Local git hooks in `.git/hooks/` (`post-commit`, `post-merge`, `post-checkout`, `post-rewrite`) rebuild `generated/`. They never fail or block a git command. Output goes to `generated/.last-refresh.log`. |
| You edit code but have not committed | Run `code-atlas\refresh.cmd` (or `python code-atlas/tools/build_atlas.py`). A hook cannot fire on file save. |
| The narrative notes may be stale | Open `generated/changes-since-review.md`. It lists code files changed since `narrative/REVIEWED_AT`. Ask Claude to "refresh the code-atlas narrative", and it will update the notes and the `REVIEWED_AT` commit. The generator cannot rewrite prose, so this part is manual by design. |

Hooks live in `.git/hooks/`, which is also local-only. If you re-clone the repo, copy `code-atlas/` and the four hook files, or ask Claude to reinstall them.

Python 3.13 or newer must be on `PATH` as `python` (the generator uses only the standard library). The generator was written against Python 3.14.

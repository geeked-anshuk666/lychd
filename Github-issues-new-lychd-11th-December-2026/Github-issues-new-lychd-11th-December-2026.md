# hexanomicon/lychd: all issues, explained (snapshot of 11 December 2026)

**What this file is.** A full copy of every issue in the new `hexanomicon/lychd` repo (22 issues: 17 open, 5 closed), with the original text and all comments kept word for word, followed by a plain-English explanation of each one: what it is about, how to approach it, and which files or areas it touches.

**Where the facts come from.**

- Issue text, comments, assignees, parent/child links and dates come from the GitHub API on 11 Dec 2026. Nothing in the "Original" and "Comments" sections has been edited.
- **Refreshed on 11 Dec 2026 (about 14:30 UTC)** after the team changed assignees and edited or added comments on #10, #17, #18 and #19. Assignee tables, comment text, leadership notes and the "things that don't add up" section below reflect that refresh. The issue bodies themselves did not change.
- The "In plain words", "How to approach it" and "What it touches" sections are my reading of the issues, checked against all 154 pages of the new docs in `Snayu_AI\lychd\docs` (see section 3b for what they do and do not contain) and the code in `Snayu_AI\lychd\src` (commit `fca59a1`, `dev` and `main`). They are interpretation, not something the team wrote. Where I am inferring, I say so.
- The repo has no pull request linked to any issue yet (`closed_by_pull_requests` is empty everywhere). PR #9 (Chirayu's "Feature/bootstrap paths") is open, but it is not attached to an issue.

**Who is who (from the issues).**

| GitHub name | Role in these issues |
| --- | --- |
| `zenithruneblade` | Author of every open issue (#10 to #26) and of the latest commits. |
| `geeked-anshuk666` | You. Assigned to #16, #19 and #20 to #26. **No longer assigned to #17 and #18** (changed on 11 Dec). Now the sole assignee of #19, and its comment says "Lead Anshuk". Still named as leader in the bodies of #16, #18 and #20 to #26. Also did #4 and #5 (closed). |
| `NavSrijan` | Your partner on #16 and #20 to #26. **Now the sole assignee of #18** (its comment says Nav leads, Anshuk supports). **No longer assigned to #17 and #19.** Did #6 (closed). |
| `Kiranchaudhary537` | Assigned to the Altar UI track (#11, #13, #14, #15), **removed from #10**. **Now the sole assignee of #17** (comment: "is leading"). Did #3 (closed). |
| `ChirayuBatra99` | Assigned to the Altar UI track (#10, #11, #13, #14, #15). Named lead on #10 (with Debayan). Opened #3 to #7 and closed them. Author of open PR #9. |
| `morichika33` | Assigned to #10. Wrote the "plain summary" comments on #10, #17, #18 and #19, and the leadership notes in them (edited on 11 Dec). The comment on #10 names "Debayan" as a lead, so this is probably Debayan's account, but the issues do not say so. |

---

## 1. The big picture

The open issues form **two big tracks** and **one stand-alone issue that ties them together**.

```text
TRACK A: the Altar web UI, built against a fake (mock) API
#12 Design and build Altar with a mock API            [parent, Backlog]
 ├─ #10 Design and document the Altar views            [Todo, being worked on now]
 ├─ #11 Build Nexus and personal Settings (SvelteKit)  [blocked by #10]
 ├─ #13 Build the Loom workflow editor
 ├─ #14 Build the Orb run viewer
 └─ #15 Build the Bridge workspace

TRACK B: making LychD installable and startable on a real machine
#16 Bootstrap LychD on Linux                           [parent, Backlog]
 ├─ #17 Prepare installation paths and storage         (lychd install / uninstall)
 ├─ #18 Load Runes and generate service definitions    (lychd bind)
 ├─ #19 Prepare Vessel for its first start
 ├─ #20 Register Linux services and start via Reactor
 ├─ #21 Initialize a Linux deployment                  (lychd init)
 └─ #22 Review the bootstrap interfaces across Linux, macOS, Windows

#23 Bring the bootstrap to macOS and Windows           [parent, Backlog]
 ├─ #24 Run the bootstrap on macOS
 └─ #25 Run the bootstrap on Windows

STAND-ALONE (depends on both tracks)
#26 Connect Nexus to the active Codex through the backend
    (comes after #21, #23 and #11, and starts from one setting designed in #10)

CLOSED (the pre-reset onboarding tasks, 3 to 7)
#3 Basic UI + local LLM list          #4 Windows Makefile
#5 Windows RAG pipeline test          #6 Linux RAG pipeline test
#7 Study Runes / Docker / Podman / KT
```

**Sub-issue summary.** GitHub reports three parent issues:

| Parent | Sub-issues | Done so far |
| --- | --- | --- |
| #12 Design and build Altar with a mock API | #10, #11, #13, #14, #15 (5) | 0 of 5 |
| #16 Bootstrap LychD on Linux | #17, #18, #19, #20, #21, #22 (6) | 0 of 6 |
| #23 Bring the LychD bootstrap to macOS and Windows | #24, #25 (2) | 0 of 2 |

#26 has no parent. #3 to #7 have no parent and no children. #16 and #23 are siblings by name and in their text (#22 links forward to #23), but #23 is **not** a sub-issue of #16.

**Delivery order the issues spell out.**

- Track A: #10 design, then #11 shared layout + Nexus + Settings, then #13 Loom, then #14 Orb, then #15 Bridge. Atlas and Applications also need issues later.
- Track B: #17 install, #18 bind, #19 Vessel startup, #20 services + Reactor, then #21 init (which uses all of them), with #22 reviewing the interfaces as they land. Then #23/#24/#25 for macOS and Windows.
- Then #26, after #21, #23 and #11.

**Work that is yours (after the 11 Dec assignee changes).** You are still an assignee on #16, #19 and #20 to #26. You were **removed as assignee from #17 and #18**: #17 now belongs to Kiran alone and #18 to Nav alone. On #19 you are now the **only** assignee, and its comment now agrees with the body ("Lead Anshuk"). Most bodies still say "Anshuk leads this issue, with Nav supporting"; the bodies of #17 ("Nav leads") and #18 ("Anshuk leads") now disagree with the new assignees and comments. See the "Things that don't add up" section at the end.

---

## 2. A 2-minute glossary of the words the issues use

These come from the new docs and code. They are the project's own vocabulary, so it helps to know them before reading the issues.

| Word | What it means here |
| --- | --- |
| **Vessel** | The LychD backend application: a Litestar (Python web framework) server. In code it starts from `lychd.app:create_app`. Today it already answers `GET /health`. |
| **Reactor** | A **planned** host service that keeps running even when Vessel is stopped. It starts Vessel, switches model runtimes, and approves host-level jobs. It does not exist in code yet. |
| **Codex** | The configuration: `lychd.toml` plus the `runes/` folder, living in the user's config directory. |
| **Rune** | A small TOML config file for one component. Per the comment on #18: "Each part of LychD has a small TOML config file called a rune." |
| **Crypt** | The local data directory (database files, working files). |
| **Altar** | The web UI. Its sections are **Nexus** (instance settings and security status), **Loom** (workflow graph editor), **Orb** (inspecting runs), **Bridge** (a workspace with Séance, Terminal, Files and Browser views), plus **Atlas** and **Applications** (neither has a written design yet). |
| **Sigil** | **Not defined anywhere in the docs yet** (`altar/nexus/Sigils.md` is an empty page). #10 pairs Users with Sigils under "Access" and asks what each Sigil grants. |
| **Animator / Soulstone / Portal** | From the Lexicon (`docs/lexicon/inner-tongue.md`): an **Animator** is "a handle for running a model locally or calling a remote provider". A **Soulstone** is an Animator with a locally managed runtime. A **Portal** is an Animator backed by a remote provider. Their Rune files live in `runes/animator/soulstones/` and `runes/animator/portals/`. |
| **Tether** | Per the Lexicon: "the native helper that connects approved WireGuard peers to LychD services", a planned private-tunnel helper. Its page lists three open questions. **A2A** (peers and capabilities in #10) has an empty covenant page (`26-a2a.md`), so its meaning is only what #10 says. |
| **Coffin** | Per the Lexicon: "a launcher that applies an OS sandbox profile to Vessel or a job and its descendants". |
| **Tomb** | A specialised container for running jobs that need their own tools or dependencies (`sepulcher/tombs.md`). |
| **Oculus** | The planned place Orb will read recorded run activity from (`covenants/29-observability.md`). Its own page is an empty stub. |
| **Quadlet** | A Podman feature: a small file that makes systemd manage a container. The first "deployment writer" will produce these. |
| **Podman Machine** | On macOS and Windows, a small Linux VM that runs containers. |
| **Btrfs / APFS / VSS** | The snapshot features on Linux, macOS and Windows used for fast database backups. |
| **Updater** | A planned host command that applies an approved config edit. |
| **Mock API** | A fake backend inside the frontend so the UI can be built and tested without a running server. |

---

## 3. What the new repo looks like today (so "what it touches" makes sense)

I listed `src/` on `dev` at `fca59a1`. This is what already exists, and what does not.

**Exists now**

- `src/backend/lychd/app.py` and `server/core.py`: the Litestar app. It registers `GET /health`, the Nexus file preview, the Nexus Paths and Execution endpoints, and the database and job-queue plugins.
- `src/backend/lychd/cli/commands.py`: the `lychd` command with only **`help`** and **`config-path`**. `cli/worker.py` adds `worker-probe` (visible through the Litestar CLI).
- `src/backend/lychd/config/`: settings, `runes/` (`animation.py`, `base.py`, `protocol.py`), `execution.py`, `server.py`, `db.py`, `jobs.py` and others.
- `src/backend/lychd/system/`: `paths.py` (the folder resolver for Linux, macOS, Windows), `processes.py`, `browse.py`, `file_access.py`, and `linux/`, `macos/`, `windows/` packages that currently hold **only constants**.
- `src/backend/lychd/domain/`: `altar/nexus/` (sandbox paths and execution routes), `sandbox/` (path policy, grants, guard), `animation/`.
- `src/backend/lychd/db/migrations/versions/0001_queue_tables.py`: the only migration so far (queue tables).
- `src/backend/tests/` and `e2e/test_worker.py`.
- `src/clients/web/`: a `package.json`, `tsconfig.json`, `src/lib/api/nexus.ts` and generated `openapi.d.ts`. **No SvelteKit app yet.**
- `Makefile` (deps, lint, test, `types`, docs), `CONTRIBUTING.md`, `AGENTS.md`, and `docs/` with sections `altar/`, `covenants/` (43 design rules), `deployments/`, `divination/`, `sepulcher/`, `lexicon/`, `references/`, `summoning.md`.

**Does not exist yet** (this is what the issues will build)

- No `lychd install`, `uninstall`, `bind` or `init` commands.
- No `LayoutService` (the issues put it in `lychd.system`).
- `src/backend/lychd/system/services/` and `system/templates/` exist only as empty `.gitkeep` folders (these look reserved for #18 to #20).
- No Reactor, no Quadlet writer, no Linux/macOS/Windows adapters beyond constants.
- No SvelteKit pages, no Vitest tests.
- `docs/summoning.md` and `docs/deployments/linux/index.md` are empty stubs (just front matter). #21 wants to fill Summoning in.
- `docs/altar/loom/`, `orb/`, `bridge/` have only mockup images with headings, no written design yet. That is what #10 asks for.

---

## 3b. State of the docs (I read all 154 pages)

I read every page under `Snayu_AI\lychd\docs`. The honest summary: **the new docs are small and mostly unwritten.** The whole tree is about 110 KB.

| Kind of page | Count | What it means |
| --- | --- | --- |
| Substantive (real prose) | 36 | Read these first (list below). |
| Mockup-only | 9 | Headings and PNG mockups, no text. Altar's Loom, Orb, Bridge, Settings and Applications pages. |
| Stubs (title + icon only) | 109 | Front matter and nothing else. |

**The 36 substantive pages:** `index.md`; `lexicon/inner-tongue.md`; `references/` (3); `deployments/index.md` and `platform-differences.md`; `altar/nexus/index.md` and `nexus/sandbox/` (`index`, `paths`, `execution`); `sepulcher/` (`reactor`, `coffin`, `processes`, `tombs`, `aspects/tether`); and these covenants: `00-license`, `01-philosophy`, `02-documentation`, `03-quality`, `04-testing`, `07-snapshots`, `08-services`, `09-security`, `10-privilege`, `11-backend`, `12-configuration`, `13-layout`, `14-workers`, `17-packaging`, `19-cli`, `25-hitl`, `29-observability`, `39-vpn`, `40-proxy`, plus the covenants `index`.

**Stub areas that matter for the open issues:**

- `summoning.md` (what #16, #21 and the whole Linux track say to write into) is empty.
- `deployments/linux`, `macos`, `windows`, `linux/tumbleweed` are empty (only `platform-differences.md` has content).
- `altar/atlas`, `altar/nexus/Sigils.md`, `compositions/` are empty; the Altar index is one sentence ("The mockups and page structure are drafts.").
- `covenants/15-frontend.md` is empty: **no frontend decisions are recorded yet** (framework choice, state handling, test layout), which matters for #11.
- `covenants/24-graph.md`, `28-workflow.md`, `26-a2a.md`, `38-iam.md`, `32-identity.md` and 19 other covenants are empty.
- All of `divination/` (21 pages: Lich, Transcendence, Transmutation), `lexicon/iron-tongue.md`, and 52 of the 57 `sepulcher/` pages (Phylactery, Vessel, Codex, Crypt, Gateway, Extensions, Aspects except Tether) are empty. The README still links to several of them.

**What this means for the issues.**

1. Many "document X" asks are literally "write a page that does not exist yet". The project's own rules (xDDD, see `01-philosophy.md`) say documentation comes first, so writing is part of the work, not an extra.
2. Words the issues use that have **no definition in the docs yet**: Sigil, Atlas, Applications, Séance, Oculus, A2A (beyond #10's one line), Compositions. The documentation rule R11 in `02-documentation.md` says every lore term must be defined in the Lexicon, so #10 should add them.
3. Where the docs do have substance, it is detailed and decision-style (Requirements, then Decision, then Open questions). The "open questions" in those pages are the best list of unresolved design points; I quote the relevant ones under each issue.
4. For your lore-video project: the new docs hold almost none of the lore (Lich, Phylactery, Transcendence are title-only here). The full lore still lives in the pre-reset archive you kept.

---

# PART A: the Altar web UI track (#12 and its sub-issues)

---

## #12 Design and build Altar with a mock API

| Field | Value |
| --- | --- |
| State | Open, project status **Backlog** |
| Author | zenithruneblade |
| Assignees | none |
| Created / updated | 2026-12-09 23:23 / 2026-12-09 23:31 (UTC) |
| Parent | none |
| Sub-issues | #10, #11, #13, #14, #15 (0 of 5 done) |
| Comments | none |
| Link | https://github.com/hexanomicon/lychd/issues/12 |

### Original body (verbatim)

> Design every Altar view and build the frontend from the approved designs on [`boostrap`](https://github.com/hexanomicon/lychd/tree/boostrap). The team should be able to use the screens and run their tests with a mocked API and no backend service.
>
> For each view, explain why someone opens it, what they can see or change, and when they would move to another screen. Propose useful interactions the current mockups miss. If trying a screen reveals a gap, update its design and record what the backend will eventually need to provide.
>
> **Planned delivery order**
>
> 1. Design and document all Altar views (#10).
> 2. Build the shared SvelteKit layout, Nexus and personal Settings (#11).
> 3. Build Loom for authoring workflows (#13).
> 4. Build Orb for inspecting runs (#14).
> 5. Build the Bridge workspace (#15). Account for its global entry point when designing the shared layout.
>
> Atlas and Applications are also in the Altar design. Add their implementation issues when the relevant designs are ready. Keep the screen-specific acceptance criteria in the child issues and real backend integration in separate work.
>
> Close this issue when every view approved in #10, including Atlas and Applications, works with the mock API.

### Comments (verbatim)

None.

### In plain words

This is the umbrella ticket for the whole web UI ("Altar"). The idea is: first **design** every screen on paper (#10), then **build** them one at a time against a fake API (#11, #13, #14, #15). Using a fake API means the front-end team never has to wait for the real backend. The issue is deliberately not about the real backend; "real backend integration" is separate work (#26 is the first slice of it).

It stays open until **every** approved view works with the mock, including **Atlas** and **Applications**, which do not have implementation issues yet. So this parent will outlive its five children.

### How to approach it

You would not "do" this issue directly. It is a tracker. What you can do:

1. Watch #10. Nothing downstream can finish its acceptance criteria until the design is approved.
2. When #10 approves Atlas and Applications designs, create the two missing child issues and attach them here, otherwise this issue can never honestly close.
3. Close it only when the mock-API app covers every approved view.

### What it touches

Nothing by itself. Its children touch `docs/altar/` (design) and `src/clients/web/` (the SvelteKit app). The docs in `docs/altar/index.md` currently say: "The mockups and page structure are drafts."

---

## #10 Design and document the Altar views, starting with Nexus

| Field | Value |
| --- | --- |
| State | Open, project status **Todo** (the only Altar issue that is "Todo", so it is the live one) |
| Author | zenithruneblade |
| Assignees | ChirayuBatra99, morichika33 (Kiranchaudhary537 was removed on 11 Dec) |
| Created / updated | 2026-12-09 22:49 / 2026-12-11 14:29 (UTC) |
| Parent | #12 |
| Sub-issues | none |
| Comments | 1 |
| Link | https://github.com/hexanomicon/lychd/issues/10 |

### Original body (verbatim)

> Start with the **Nexus overview**. Use the existing mockups as a guide for which elements belong on screen and roughly where they go. Work out what each element shows, what appears in the right sidebar and in what order, how editing works, and what happens when a change is saved. Use mockups to show different screens and states. Describe navigation and behavior in the text.
>
> For every Altar view, explain what someone comes there to do, what belongs on that screen, and when they would move to another. Propose useful actions or information that are missing from the current mockups and explain why they belong. For editable settings, spell out what changes on save and who should see the change.
>
> Suggested Nexus sections:
>
> - **Sandboxing** — Paths and Execution. Which folders can LychD access? What can run, and which settings can the operator change?
> - **Animators** — An overview, with views for Soulstones and Portals. What do they have in common, and what details belong to each type?
> - **Access** — Users and Sigils. Who has access to this instance, what does each Sigil grant, and how are the two related?
> - **A2A** — Peers and Capabilities. Which peers are reachable through Tether, what does each advertise, what does this instance share, and which capabilities can a graph use?
>
> Use the Nexus review as the starting point for the rest of Altar. Keep **Bridge** accessible throughout and describe how it works across views. Question the existing layout where needed. For example, where should the top-level Altar icon lead, and does it earn its place?
>
> Group views into sections and subpages, update the navigation, and put each mockup beside its explanation. Keep the YAML `description` on every page and section `index.md` specific enough for an AI agent to find the right content. [Altar docs on `boostrap`](https://github.com/hexanomicon/lychd/tree/boostrap/docs/divination/altar) · [Existing mockups](https://github.com/hexanomicon/lychd/tree/boostrap/docs/assets/altar) · [Documentation ADR and PCL guidance](https://github.com/hexanomicon/lychd/blob/boostrap/docs/covenants/02-documentation.md#progressive-context-loading-pcl)
>
> Use [lychd-old](https://github.com/hexanomicon/lychd-old) for inspiration and AI to generate or refine mockups. Write the final docs yourselves, in plain English. Work out the details you can and record specific questions where a decision is still open.
>
> **Scope:** Documentation and mockups for all Altar views. No code required.

### Comments (verbatim)

**morichika33**, 2026-12-10 13:42 UTC, last edited 2026-12-11 14:13 UTC ([link](https://github.com/hexanomicon/lychd/issues/10#issuecomment-7587961373)):

> Altar is the web UI. There's no code here, only design: for each page, write down why someone opens it, what's on screen, how editing and saving work, and where they go next. Show it with AI-drawn mockups. Start with Nexus (settings such as which folders LychD can access and which commands it can run), then the other pages. The SvelteKit UI (#11 onward) is built from these approved designs, so this task unblocks the frontend.
>
> Lead by Chirayu & Debayan

### In plain words

This is a **writing and drawing** task, not a coding task. For every screen in the web UI, the team has to answer four questions in plain English: why would someone open this screen, what do they see, how do they edit and save, and where do they go next? Mockups (pictures of the screens, AI-drawn is fine) sit next to the text.

It starts with **Nexus**, the page where an operator sees and changes how their LychD instance is set up. The issue suggests four Nexus sections: **Sandboxing** (which folders LychD can touch, what it may run), **Animators** (model runtimes, split into Soulstones and Portals), **Access** (users and Sigils), and **A2A** (peers reachable through Tether, and what each shares). Then the same treatment for Loom, Orb, Bridge, Atlas and Applications.

It also invites some questioning of the existing layout, for example "where should the top-level Altar icon lead, and does it earn its place?" and says to keep **Bridge** reachable from every view.

This one issue unblocks the whole front end, because #11, #13, #14 and #15 all say "after the design in #10 is approved".

### How to approach it

You are not assigned, and the comment no longer mentions you or Nav as supporters (the earlier version said "Nav and Anshuk can be supporter in need"). Chirayu and Debayan lead, so this is not your task. If you are pulled in anyway, a sensible order:

1. Read the existing design pages in `docs/altar/` and the mockup images in `docs/assets/altar/`.
2. Read `docs/altar/nexus/index.md`, `sandbox/paths.md`, `sandbox/execution.md` and `Sigils.md` first, because they are the most developed.
3. For each screen, write four short sections (why, what's on it, how it saves, where next) and put the mockup beside it.
4. Give each page and each section `index.md` a specific YAML `description`, so an AI agent can find it (the documentation rule is in `docs/covenants/02-documentation.md`).
5. Where a decision is not made, write it as a specific open question, not a guess.
6. For settings, always say what happens on save and **who sees the change**. The configuration rules in `docs/covenants/12-configuration.md` matter here: in the default "locked" mode Nexus saves a *draft* and the operator applies it with a host command, while in the opt-in "writable" mode the edit goes straight into the active Codex.
7. Know what is already written so you do not redo it. **Written:** `altar/nexus/index.md` (instance overview, security status, file preview, sandbox API), `nexus/sandbox/index.md`, `paths.md` and `execution.md`. **Mockups only, no text:** Loom (`loom/index.md` and `inspector/`), Orb (`orb/index.md` and `viewer.md`), Bridge, Settings, Applications. **Empty pages:** Atlas and `nexus/Sigils.md`. The Nexus overview has two mockups (`instance-overview.png`, `capabilities-inspector.png`) but no pages yet for Animators, Access or A2A.
8. Follow the documentation rules in `docs/covenants/02-documentation.md` for every page you add: a one-word title, a unique icon (each icon belongs to one page only), an italic motto right after the title, an **Introduction** admonition, third-person prose with no "you", one line per paragraph in the source, every new lore term defined in the Lexicon, and a specific YAML `description` for discovery. Check links and run `make docs-build` (a strict build) before opening the PR. Per `01-philosophy.md` all published text must have human review ("No slop"), which matches the issue's "write the final docs yourselves".

### What it touches

Docs only:

- `docs/altar/` (every page: `index.md`, `nexus/`, `loom/`, `orb/`, `bridge/`, `atlas/`, `applications/`, `settings.md`)
- `docs/assets/altar/` (the mockup images)
- Navigation: the `.nav.yml` files in each docs folder (for example `docs/.nav.yml` and `docs/altar/.nav.yml`), read by the awesome-nav plugin that `zensical.toml` enables
- Reference only: `docs/covenants/01-philosophy.md`, `02-documentation.md`, `12-configuration.md`, `09-security.md`, `docs/lexicon/inner-tongue.md` (to add the new terms)

The issue links the older repo `hexanomicon/lychd-old` for inspiration.

> Note: the issue links point at the `boostrap` branch. The same `docs/altar/` content is now on `dev`/`main`.

---

## #11 Build Nexus and personal Settings in SvelteKit

| Field | Value |
| --- | --- |
| State | Open, project status **Todo** |
| Author | zenithruneblade |
| Assignees | Kiranchaudhary537, ChirayuBatra99 |
| Created / updated | 2026-12-09 23:09 / 2026-12-09 23:31 (UTC) |
| Parent | #12 |
| Sub-issues | none |
| Comments | none |
| Link | https://github.com/hexanomicon/lychd/issues/11 |

### Original body (verbatim)

> **Blocked by #10.**
>
> Set up SvelteKit and TypeScript in `clients/web` on the [`boostrap` branch](https://github.com/hexanomicon/lychd/tree/boostrap). Implement all Nexus and personal Settings views approved in #10, including navigation, sidebars, and editing flows.
>
> - Use a mocked API that keeps changes for the current session. A saved value should still be there when the user leaves the view and returns.
> - Share the Altar layout, navigation, sidebars, lists, and form controls across both sections. Leave room for Bridge in the global navigation, as shown in #10. Keep page-specific fields and API calls in their views so Compositions, Loom, Orb, and Bridge can reuse the components.
> - Cover the main editing flows with automated Vitest tests that interact with the UI. Verify that saved changes appear when a view is reopened, cancelling preserves the original value, and a failed save keeps the edit available for retry.
>
> Add the frontend development, test, and build commands to `CONTRIBUTING.md`. The tests must run with a single command and no backend service. If building a screen exposes a missing interaction, update the design and record what the real backend should do. Codex integration is a separate issue.

### Comments (verbatim)

None.

### In plain words

This is where the web app actually starts to exist. It sets up the SvelteKit + TypeScript project and builds the **shared frame** of Altar (layout, navigation, sidebars, lists, form controls) plus the first two sections: **Nexus** and **personal Settings**.

All data comes from a fake API that remembers changes for the current browser session. If you edit a value, leave the page and come back, your saved value must still be there. Tests (Vitest, which drives the UI) check three things: a saved change shows up when you reopen the view, "cancel" keeps the original, and a failed save leaves the edit open so you can retry.

The key design pressure is **reuse**: the layout and components built here will carry Loom, Orb, Bridge and Compositions later, so page-specific fields and API calls must stay inside each view, not in the shared components. And it must reserve a slot for **Bridge** in the global navigation now, even though Bridge is built last.

It says explicitly "Blocked by #10": no coding until the design is approved.

### How to approach it

1. Wait for (or help finish) #10's Nexus design. The exact screens depend on it.
2. Set up SvelteKit + TypeScript in the web client folder, and decide the folder layout of `src/lib` (shared components) versus per-view code.
3. Build the shared shell first: layout, nav (with the Bridge slot), right sidebar, list and form components.
4. Build a small mock API layer that holds state in memory for the session and can be told to fail a save, so the "failed save" test is possible.
5. Build Nexus views and Settings against that layer, then write the Vitest tests for the three behaviours above.
6. Document the dev, test and build commands in `CONTRIBUTING.md`, and make sure one command runs all tests with no backend.
7. When a screen reveals a missing interaction, update the design (#10's docs) and write down what the real backend must provide (this feeds #26).
8. Follow the repo's own testing rule (`docs/covenants/04-testing.md`): each client keeps its tests alongside its code under `src/clients/`, so the Vitest tests belong in `src/clients/web/`, not in `src/backend/tests/`. And since `11-backend.md` says changes to API requests and responses must be checked against Altar before merge, keep using the generated `openapi.d.ts` types in the mock layer so the mock cannot drift from the real contract.

### What it touches

- `src/clients/web/` (new SvelteKit app: `package.json` and `tsconfig.json` already exist; today there is only `src/lib/api/nexus.ts` and the generated `openapi.d.ts`)
- `CONTRIBUTING.md` (add frontend commands; its "Altar API client" section already mentions `make deps`, `make types` and `npm --prefix src/clients/web run check`)
- `Makefile` (`deps` already runs `npm ci` in `src/clients/web` when a `package.json` exists, and `types` generates the TypeScript contract from the Vessel API)
- `docs/altar/` (design updates as gaps are found)
- `.github/workflows/python.yml`: its web step already runs `npm ci`, `make types`, a diff check on `openapi.d.ts` and `npm run check` for the client. Adding the new Vitest command there is the natural way to run the tests in CI (my inference; the issue does not ask for it)
- `docs/covenants/15-frontend.md` is an empty page, so there is no recorded frontend decision to follow; consider writing it as part of this issue

> Note: the issue says `clients/web`. In the current repo it is `src/clients/web`.

---

## #13 Build the Loom workflow editor

| Field | Value |
| --- | --- |
| State | Open, project status **Backlog** |
| Author | zenithruneblade |
| Assignees | Kiranchaudhary537, ChirayuBatra99 |
| Created / updated | 2026-12-09 23:24 / 2026-12-09 23:32 (UTC) |
| Parent | #12 |
| Sub-issues | none |
| Comments | none |
| Link | https://github.com/hexanomicon/lychd/issues/13 |

### Original body (verbatim)

> Build the Loom editor in the shared Altar layout from #11. Use Svelte Flow (xyflow) to show the full workflow graph. Users can zoom out to the whole graph, pan, zoom in, and connect nodes.
>
> In the node inspector, show each attribute and let the user edit its configured value or expression, such as `filename = {{ inputs.filename }}`. Consider using the same inspector layout in Loom and Orb.
>
> Use a sample workflow and a mocked API. Add the screen details and acceptance tests here after the Loom design in #10 is approved.
>
> **Delivery order:** After Nexus and personal Settings (#11), before Orb (#14).

### Comments (verbatim)

None.

### In plain words

Loom is where someone **draws a workflow** as a graph of connected nodes. This issue builds that editor with Svelte Flow (a node-graph library): you can zoom out to see the whole graph, pan around, zoom in, and connect nodes.

Clicking a node opens an **inspector** listing its attributes. Each attribute holds either a fixed value or an expression, like `filename = {{ inputs.filename }}` (a template that pulls the value from the workflow's input at run time). The user can edit those.

It runs on a sample workflow and a mock API. The detailed screen list and acceptance tests are **not written yet**; they get added to this issue after the Loom design is approved in #10.

### How to approach it

1. Wait for #11 (shared layout) and the Loom design in #10.
2. Prove the graph canvas first with a hard-coded sample workflow (zoom, pan, connect).
3. Build the node inspector as a reusable component, because the issue hints it should be shared with Orb (#14).
4. Treat expressions such as `{{ inputs.filename }}` as text values for now. The mock API just stores them.
5. Ask for the acceptance criteria to be added to the issue before you write tests.

### What it touches

- `src/clients/web/` (a new Loom route plus the shared inspector component)
- `docs/altar/loom/` (today: `index.md` with two mockups, `inspector/index.md`, `agent.md`, `artifact.md`, `subgraph.md`: these describe the node types the inspector must handle)
- There is no written Loom reference to follow: `docs/covenants/24-graph.md` and `28-workflow.md` are title-only pages, and the Loom pages hold only mockup images. Settle the design in #10 first. The inspector pages' descriptions say what the inspector must show: an agent's inputs and outputs (`agent.md`), an artifact's schema, producer and consumers (`artifact.md`), and a subgraph's agents, artifacts and boundary connections (`subgraph.md`). The mockup images are in `docs/assets/altar/loom/`

---

## #14 Build the Orb run viewer

| Field | Value |
| --- | --- |
| State | Open, project status **Backlog** |
| Author | zenithruneblade |
| Assignees | Kiranchaudhary537, ChirayuBatra99 |
| Created / updated | 2026-12-09 23:25 / 2026-12-09 23:26 (UTC) |
| Parent | #12 |
| Sub-issues | none |
| Comments | none |
| Link | https://github.com/hexanomicon/lychd/issues/14 |

### Original body (verbatim)

> Build the Orb viewer for a sample run of a Loom workflow. Give each run its own tinted bubble. Users can inspect a run and its steps without displaying the entire graph.
>
> For the selected node, the inspector shows its inputs, outputs, and any error. Show each attribute’s name, its configured value or expression, and the actual value used in that run. For example, `filename` was configured as `{{ inputs.filename }}` and resolved to `report.pdf`. Explore reusing the Loom inspector layout.
>
> Use mocked run data. Add the screen details and acceptance tests here after the Orb design in #10 is approved.
>
> **Delivery order:** After Loom (#13), before Bridge (#15).

### Comments (verbatim)

None.

### In plain words

If Loom is where you design a workflow, Orb is where you **look at one that already ran**. Each run gets its own tinted "bubble" so runs are easy to tell apart. You can step through a run without drawing the whole graph.

For the node you select, the inspector shows its inputs, outputs and any error. The important detail: it shows, per attribute, both the **configured** value (the expression, such as `{{ inputs.filename }}`) and the **actual** value that run used (`report.pdf`). That "configured versus actual" pairing is the whole point of Orb.

Everything uses mocked run data. Like Loom, the detailed screens and tests will be added after the Orb design lands in #10.

### How to approach it

1. Wait for Loom (#13) because Orb should reuse its inspector layout.
2. Define a small mocked "run" data shape: a run id, a list of steps, and for each step its inputs, outputs, error and resolved attributes.
3. Build the run list and the run bubble, then the step list, then the inspector.
4. Keep the inspector component shared with Loom, with a "configured only" mode in Loom and "configured + actual" in Orb.

### What it touches

- `src/clients/web/` (Orb route plus shared inspector)
- `docs/altar/orb/` (today: `index.md` with three mockups, plus `viewer.md`)
- `docs/covenants/29-observability.md`: Orb will read recorded run activity from **Oculus** (planned; its page is an empty stub), using OpenTelemetry for HTTP requests and Pydantic AI's Logfire integration for model calls. The page also says plainly that **Vessel currently emits only structured logs**, so there is nothing real for Orb to display yet. That is why this issue uses mocked run data. `altar/orb/viewer.md` describes a selected **attempt**'s recorded inputs, outputs and activity, so a run appears to be made of attempts. Use that word in the mock data shape

---

## #15 Build the Bridge workspace

| Field | Value |
| --- | --- |
| State | Open, project status **Backlog** |
| Author | zenithruneblade |
| Assignees | Kiranchaudhary537, ChirayuBatra99 |
| Created / updated | 2026-12-09 23:25 / 2026-12-09 23:25 (UTC) |
| Parent | #12 |
| Sub-issues | none |
| Comments | none |
| Link | https://github.com/hexanomicon/lychd/issues/15 |

### Original body (verbatim)

> Build the Bridge workspace in the shared Altar layout from #11. Keep its entry point available across Altar. Implement the Séance, Terminal, Files, and Browser views from the approved design.
>
> Use mocked sessions and data so the team can try the workspace without connecting to a live terminal, filesystem, or browser service. Add the screen details and acceptance tests here after the Bridge design in #10 is approved.
>
> **Delivery order:** After Orb (#14). The shared navigation already accounts for Bridge in #11.

### Comments (verbatim)

None.

### In plain words

Bridge is a **workspace** that should be reachable from anywhere in Altar. It has four views: **Séance** (the conversation with the Lich, i.e. the chat), **Terminal**, **Files**, and **Browser**. This issue builds those four views with fake sessions and fake data, so nobody needs a live terminal, filesystem or browser service to try it.

Because Bridge is global, #11 already reserves its slot in the main navigation. This issue fills that slot in.

(The docs do not define "Séance". The "chat" meaning is my guess from the name. The issue only lists the four views.)

### How to approach it

1. Wait for #14 and the Bridge design in #10.
2. Build the four views as separate routes or panes behind one Bridge entry point.
3. Mock each one: a scripted chat, a fake terminal that echoes commands, a small fake file tree, and a stub browser pane.
4. Make sure Bridge stays usable from other views (the issue's "entry point available across Altar").

### What it touches

- `src/clients/web/` (Bridge entry in the global navigation and four view components)
- `docs/altar/bridge/` (today: `index.md` with four mockups: Séance, Terminal, Files, Browser)
- Reference: `docs/covenants/09-security.md` (file tools must deny reads of protected credential files; secret values stay out of prompts, tool results and logs) and `docs/altar/nexus/sandbox/` (Paths and Execution). Nothing in the docs describes the Bridge views beyond their four mockups in `docs/assets/altar/bridge/`

---

# PART B: the Linux bootstrap track (#16 and its sub-issues)

> This is **your track**. You and Nav are assignees on every issue below. Read #16 first, then work down the list in the order the sub-issues build on one another: #17 → #18 → #19 → #20 → #21, with #22 reviewing as they land.

**The track in one picture.** Today, running LychD means a developer typing `uv run … litestar run` by hand. The goal of this track is that a **normal Linux user** (no root) can run a few `lychd` commands and end up with Vessel (the backend) and PostgreSQL running as managed services, restartable, and re-runnable without losing data.

```text
lychd install  → creates the folders (+ snapshot-capable storage), hands over an admin script if needed   (#17)
lychd bind     → reads the Runes (TOML), validates them, generates service definitions (Quadlets)         (#18)
Vessel itself  → must start cleanly, answer /health, talk to the database                                  (#19)
Reactor + init → register the services with systemd, start them in the right order                         (#20)
lychd init     → does all of the above in one go, safely re-runnable                                       (#21)
review         → check that none of it only works on Linux                                                 (#22)
```

---

## #16 Bootstrap LychD on Linux

| Field | Value |
| --- | --- |
| State | Open, project status **Backlog** |
| Author | zenithruneblade |
| Assignees | NavSrijan, geeked-anshuk666 |
| Created / updated | 2026-12-10 00:02 / 2026-12-10 00:06 (UTC) |
| Parent | none |
| Sub-issues | #17, #18, #19, #20, #21, #22 (0 of 6 done) |
| Comments | none |
| Link | https://github.com/hexanomicon/lychd/issues/16 |

### Original body (verbatim)

> Set up LychD from a regular Linux user account and bring Vessel up using the selected configuration. Build the shared interfaces as each feature lands and implement the Linux adapters first. Follow the [`boostrap` branch](https://github.com/hexanomicon/lychd/tree/boostrap).
>
> Start with installation, Runes and the Vessel application. Then register services, connect them through `lychd init`, and review the same flow for macOS and Windows. Document each interface with the change that introduces it. Put the operator’s commands in [Summoning](https://github.com/hexanomicon/lychd/blob/boostrap/docs/summoning.md).
>
> Close this when a clean Linux user account can complete both documented setups, resume after an admin step, and repeat setup with existing data intact.
>
> Anshuk leads this issue, with Nav supporting.

### Comments (verbatim)

None.

### In plain words

The goal sentence is the "definition of done": **a clean Linux user account can complete both documented setups, resume after an admin step, and repeat setup with existing data intact.**

"Both documented setups" are the two examples that show up in #18 and #21:

1. **Native Vessel + managed container PostgreSQL**: Vessel runs as a normal process, PostgreSQL runs in a Podman container that LychD manages.
2. **Rootless container Vessel + external PostgreSQL**: Vessel runs in a rootless Podman container; the database is somewhere else that the operator looks after.

"Resume after an admin step" means: some setup steps need administrator rights (for example preparing a Btrfs subvolume). LychD must not fail; it should explain why, give the user a script to run as admin, and then **continue as the original user** once the admin is done.

Two working rules for the track: build the **shared interface** first and the **Linux adapter** second (so macOS and Windows can plug in later), and **document each interface in the same change that introduces it**, with the user-facing commands going into `docs/summoning.md` (currently an empty page).

### How to approach it

You lead, so treat this as the coordinating issue:

1. Keep the sub-issues in order. #17 (paths, now Kiran's), #18 (bind, now Nav's) and #19 (Vessel, yours) can start in parallel because they do not need each other; #20 (services/Reactor) needs the service definitions from #18; #21 (init) needs all of them; #22 starts as soon as the first Linux interfaces land.
2. Agree on the **platform interface** early (the issue wants adapters per OS), because every sub-issue plugs into it. A good first step is a short written interface proposal that Nav and you both sign off.
3. Make the "done" test concrete: write down (in `docs/summoning.md`) the exact clean-account walk-through for both setups, then make an automated version.
4. Close only when that clean-account run works, including the "admin step in the middle" and the "run it twice" cases.

### What it touches

Everything in the sub-issues, so overall:

- `src/backend/lychd/system/` (layout, platform adapters, services, templates)
- `src/backend/lychd/cli/` (new `install`, `uninstall`, `bind`, `init` commands)
- `src/backend/lychd/config/runes/` (typed Rune models)
- `src/backend/lychd/server/` and `app.py` (Vessel startup, health)
- `docs/summoning.md`, `docs/deployments/` (Linux, macOS, Windows, differences), `docs/covenants/08-services.md`, `10-privilege.md`, `12-configuration.md`, `13-layout.md`, `19-cli.md`
- Tests in `src/backend/tests/` and `e2e/`

---

## #17 Prepare installation paths and storage on Linux

| Field | Value |
| --- | --- |
| State | Open, project status **Backlog** |
| Author | zenithruneblade |
| Assignees | Kiranchaudhary537 (NavSrijan and geeked-anshuk666 were removed on 11 Dec) |
| Created / updated | 2026-12-10 00:03 / 2026-12-11 14:29 (UTC) |
| Parent | #16 |
| Sub-issues | none |
| Comments | 2 |
| Link | https://github.com/hexanomicon/lychd/issues/17 |

### Original body (verbatim)

> Implement `lychd install` and `lychd uninstall` around a `LayoutService` in `lychd.system`. Document its platform interface and implement the Linux paths and storage first. Decide where managed PostgreSQL data and backups live, and prepare Btrfs subvolumes where supported.
>
> Run as the regular user. Print readable terminal output for each path created, already present, kept or removed. Define uninstall options for keeping the database, backups, config and cache. When a step needs administrator rights, explain why and generate a reviewable script for just those steps through the platform adapter. On rerun, check what the administrator completed and continue under the original user.
>
> Test a fresh install, a second install, a partial admin step and uninstall with preserved data. Document the commands and the layout.
>
> Nav leads this issue, with Anshuk supporting.

### Comments (verbatim)

**morichika33**, 2026-12-10 13:36 UTC, last edited 2026-12-11 14:11 UTC ([link](https://github.com/hexanomicon/lychd/issues/17#issuecomment-7587800976)):

> Install and uninstall
> lychd install creates every folder LychD needs and prints what it created or found. The database folders get storage that supports instant snapshots for backups: Btrfs on Linux first, the Mac and Windows equivalents later. If a step needs admin rights, LychD doesn't fail. It explains why and hands the user a short script to run. Run install again and it picks up where it stopped. lychd uninstall removes everything, with options to keep the database, backups and config

**morichika33**, 2026-12-11 14:09 UTC ([link](https://github.com/hexanomicon/lychd/issues/17#issuecomment-7623085394)):

> @Kiranchaudhary537  is leading, @geeked-anshuk666  might come handy as support.

### In plain words

Build the two commands `lychd install` and `lychd uninstall`. Internally they sit on a new class, `LayoutService`, in the `lychd.system` package. The service answers "where do things live on this machine?" and creates or removes them.

What it must do:

- Create every folder LychD needs, running as the **regular user**, and print one readable line per path: created, already there, kept, or removed.
- Decide where the **managed PostgreSQL data and backups** go, and on filesystems that support it prepare **Btrfs subvolumes** (so the database can be snapshotted instantly for backups; see `docs/covenants/07-snapshots.md`).
- When something needs admin rights, **don't fail**: explain why, generate a short **reviewable script** for just those steps (through the platform adapter), and on the next run check what the admin finished and carry on as the original user.
- `uninstall` takes options to keep the database, the backups, the config and the cache.

**Leadership changed on 11 Dec:** the body still says "Nav leads this issue, with Anshuk supporting", but the assignee is now Kiran alone and the new comment says Kiran leads and you "might come handy as support". You are no longer assigned, so any role is support only. Nav is no longer on it.

### How to approach it

1. Start from what exists. `src/backend/lychd/system/paths.py` already resolves config, data and cache directories on Linux (XDG), macOS and Windows. The layout rules and planned sub-paths are in `docs/covenants/13-layout.md`: Codex (`runes/animator/soulstones/`, `portals/`), Crypt (`lab/`, `core/`, `extensions/`, `postgres/data/`) and Cache (`assembly/`).
2. Design `LayoutService` as an interface plus a Linux implementation. The Linux adapter lives under `system/linux/` (today only constants).
3. Make every action **idempotent**: "already present" is a normal result, not an error. That is what makes "run install again and it picks up where it stopped" true.
4. Model each step as either "user can do this" or "needs admin". Collect the admin steps into one script file the user can read before running.
5. After the admin runs the script, a rerun must *detect* what is now done instead of redoing it.
6. Tests the issue asks for: fresh install, second install, partial admin step, uninstall with preserved data.
7. Document the commands and the folder layout (in `docs/summoning.md` and the layout covenant).

Open design questions you will hit: where exactly the Postgres data and backups live, and what happens on a filesystem that is not Btrfs.

Two covenants already record the unresolved parts, so answer them here and write the decision down:

- `docs/covenants/17-packaging.md` (Packaging): "Which files and volumes should uninstall retain by default, and how should the operator explicitly request their removal?" Also, the installer must identify the services it registered and the protected files it installed. Service IDs cover the registration part; **ownership tracking for protected files "remains open"**. That is what `lychd uninstall` needs to be able to do safely.
- `docs/covenants/07-snapshots.md` (Snapshots): a filesystem snapshot is only an "optional shortcut" and counts only if it captures the **entire** PostgreSQL cluster, including WAL and all tablespaces, at one consistent point. Otherwise PostgreSQL's own backup tools are the recovery path. So "prepare Btrfs subvolumes" must put the whole cluster on one subvolume.

### What it touches

- New: `src/backend/lychd/system/` layout service and Linux adapter; likely uses the empty `system/templates/` for the admin script
- `src/backend/lychd/cli/commands.py` (new `install`/`uninstall` commands next to `help` and `config-path`)
- `src/backend/lychd/system/constants.py` and `linux/constants.py` (shared `PATH_*` constants; the layout rules say they are `Final[Path]`)
- Tests: `src/backend/tests/unit/system/` and an integration test (look at `test_paths.py` for the style)
- Docs: `docs/summoning.md`, `docs/covenants/13-layout.md`, `docs/covenants/07-snapshots.md`, `docs/covenants/17-packaging.md`, `docs/deployments/linux/`
- House rules for the code: Google-style docstrings on every function, strict BasedPyright typing and 80% branch coverage (`docs/covenants/03-quality.md`, `04-testing.md`)

---

## #18 Load Runes and generate service definitions with `lychd bind`

| Field | Value |
| --- | --- |
| State | Open, project status **Backlog** |
| Author | zenithruneblade |
| Assignees | NavSrijan (geeked-anshuk666 was removed on 11 Dec) |
| Created / updated | 2026-12-10 00:04 / 2026-12-11 14:29 (UTC) |
| Parent | #16 |
| Sub-issues | none |
| Comments | 1 |
| Link | https://github.com/hexanomicon/lychd/issues/18 |

### Original body (verbatim)

> Implement `lychd bind` against the approved local Codex so it works before Vessel starts. Load TOML into typed Rune models and write TOML with field descriptions and defaults. Validate the whole configuration before writing, including collisions such as two services claiming the same host port.
>
> Document two examples: native Vessel with managed container PostgreSQL, and rootless container Vessel with external PostgreSQL. Record where the first approved configuration comes from, how each component runs, and when Vessel should start.
>
> Transform an approved Rune into a deployment definition with a stable service ID, then render a typed Quadlet target. Document the loader, transformer and writer interfaces so another target such as Compose can reuse the definitions. Test repeat runs and invalid input preserving the last good output.
>
> Anshuk leads this issue, with Nav supporting.

### Comments (verbatim)

**morichika33**, 2026-12-10 13:38 UTC, last edited 2026-12-11 14:10 UTC ([link](https://github.com/hexanomicon/lychd/issues/18#issuecomment-7587858224)):

> Each part of LychD has a small TOML config file called a rune. bind reads them, checks the whole setup is valid (for example, no two services on the same port), and turns them into Podman service files. That needs three pieces: a reader (TOML → Python object), a writer (Python object → TOML with a comment and default for every setting), and a converter (config → service file). Keep these generic so a Docker Compose output can be added later. Open questions: whether descriptions go in Field(description=…) or as a docstring under each field, and whether to use Jinja2 templates for the service files
>
>
> Nav leads this issue, with Anshuk supporting.

### In plain words

`lychd bind` is the command that **turns configuration into runnable services**. It reads each component's Rune (a small TOML file), checks the **whole** setup is valid before it writes anything (the classic example: two services claiming the same host port), and produces the service files that systemd and Podman will run (Quadlets).

The comment breaks it into three generic pieces:

1. **Loader**: TOML → typed Python Rune objects.
2. **Writer**: Python object → TOML, with a description and default beside every setting.
3. **Transformer/renderer**: approved Rune → deployment definition (with a **stable service ID**) → typed Quadlet file.

They are kept generic on purpose, so another output such as Docker Compose can reuse the same deployment definitions later.

It must work **before Vessel starts**, which is why it reads the "approved local Codex" and not anything that needs a running server. Two hard requirements: repeat runs give the same result, and **invalid input leaves the last good output in place**.

The comment lists two open questions: do field descriptions go in `Field(description=…)` or in a docstring under each field, and should the service files use **Jinja2 templates**?

### How to approach it

**Leadership changed on 11 Dec:** the body still says "Anshuk leads this issue, with Nav supporting", but the assignee is now Nav alone and the edited comment says "Nav leads this issue, with Anshuk supporting". You are no longer assigned, so you are the supporter. A good deal of the groundwork exists:

1. Read `src/backend/lychd/config/runes/` (`base.py`, `animation.py`, `protocol.py`) and `config/toml.py`. Today the app can already load settings. Check how much typed Rune loading exists before designing a new loader.
2. Read `docs/covenants/08-services.md` ("Deployment definitions": the definition records a stable service ID, image reference, arguments, ports, mounts) and `12-configuration.md` ("Configuration modes").
3. Write the **validation pass first**: load all Runes, then check cross-rune rules (port collisions, ids) in one place before any file is written.
4. Write the transformer as a pure function (approved Rune in, deployment definition out), then a Quadlet renderer behind a small writer interface, so Compose can be added later.
5. Make writes safe: render to a temp file, validate, then atomically replace. That gives "invalid input preserves the last good output" for free.
6. Decide the two open questions with Nav and write the decision into the docs. (A hint, not a rule: Jinja2 is already a common choice for generating unit files; the empty `system/templates/` folder suggests templates were expected.)
7. Document two worked examples (see #16) and the loader/transformer/writer interfaces.
8. Tests: repeat runs, invalid input, port collision.
9. Put the code where `docs/covenants/11-backend.md` says it belongs. Its package table assigns `system/containers/` to "translate approved mounts and network access into container runtime operations", and `system/services/` to "register, start, stop, and inspect managed services" (that second one is #20's side). Neither package exists yet; today `system/services/` and `system/templates/` are empty `.gitkeep` folders. `08-services.md` adds two rules the writer must respect: it must report any required setting its target cannot enforce **before installation**, and image references are pinned by digest.

### What it touches

- `src/backend/lychd/config/runes/` (typed Rune models, descriptions and defaults) and `config/toml.py`
- New code for the loader/transformer/writer, probably under `system/` using the empty `system/services/` and `system/templates/` folders
- `src/backend/lychd/cli/commands.py` (the `bind` command)
- `docs/covenants/08-services.md`, `12-configuration.md`, `docs/summoning.md`
- Tests next to `src/backend/tests/unit/config/` (for example `test_unique.py` already tests uniqueness checks)

---

## #19 Prepare Vessel for its first start

| Field | Value |
| --- | --- |
| State | Open, project status **Backlog** |
| Author | zenithruneblade |
| Assignees | geeked-anshuk666 (NavSrijan was removed on 11 Dec) |
| Created / updated | 2026-12-10 00:04 / 2026-12-11 14:29 (UTC) |
| Parent | #16 |
| Sub-issues | none |
| Comments | 1 |
| Link | https://github.com/hexanomicon/lychd/issues/19 |

### Original body (verbatim)

> Review the Litestar app factory and imports, server configuration, database setup and worker startup. Decide which initial tables and SQLAlchemy models have a concrete use, who applies migrations, and when workers may start.
>
> Check the project tree, Makefile, `pyproject.toml`, `AGENTS.md` and `CONTRIBUTING.md` against the bootstrap commands. Make the native executable and a runnable, pinned container image available for Linux integration.
>
> Document and test the developer startup commands, HTTP health check and database connection. The integration task should be able to launch either form of Vessel.
>
> Anshuk leads this issue, with Nav supporting.

### Comments (verbatim)

**morichika33**, 2026-12-10 13:38 UTC, last edited 2026-12-11 14:12 UTC ([link](https://github.com/hexanomicon/lychd/issues/19#issuecomment-7587873574)):

> A health check of the foundation before we build on it. Is config loading right, which database tables do we really need, how do migrations and background workers start, does the app start fast, and are the folder layout, Makefile, pyproject.toml and contributor docs correct? It's done when the app starts, passes a health check and talks to the database.
>
> Lead Anshuk

### In plain words

Before anything can install or register Vessel, Vessel itself has to be **a clean, predictable thing that starts**. This issue is a review plus a clean-up of the backend foundation:

- Is the Litestar app factory (`create_app`) and its imports sane?
- Is config loading right, and does the server start quickly?
- Which **database tables and SQLAlchemy models** actually have a use right now? (Today there is a single migration, `0001_queue_tables.py`, which creates the job-queue tables.) Who runs migrations, and when may background workers start?
- Do the project tree, `Makefile`, `pyproject.toml`, `AGENTS.md` and `CONTRIBUTING.md` agree with the commands the bootstrap will use?
- Produce two ways to run it: a **native executable** and a **runnable, pinned container image**, so #21 can launch either.

Done means: the app starts, passes the HTTP health check (`GET /health`, which already returns `{"status": "ok"}`), and talks to the database.

**Leadership is now settled:** you are the sole assignee, the comment says "Lead Anshuk", and the body says Anshuk leads. (Earlier the comment said "Lead Kiran, supported by Chirayu and Debayan"; it was edited on 11 Dec.) The body still mentions Nav as supporting, but Nav is no longer assigned.

### How to approach it

1. Start the app the documented way and note anything that is slow or breaks: `uv run --locked --extra server litestar --app lychd.app:create_app run --host 127.0.0.1 --port 7134` (from `CONTRIBUTING.md`).
2. Read `src/backend/lychd/app.py`, `server/core.py` (`AppInit`), `server/plugins.py`, `server/jobs.py`, `config/db.py`, `config/server.py`, `config/jobs.py`. The `AppInit.on_app_init` code only registers SQLAlchemy and the job queue when a PostgreSQL URL is set; check whether that is the behaviour you want for first start.
3. Decide and document who applies migrations (`litestar … database upgrade` today) and when workers (`litestar … queues run`) may start. For managed PostgreSQL, the design says Reactor waits until the database accepts connections before starting Vessel (see `docs/sepulcher/reactor.md`).
4. Remove tables/models with no real use, or document why they exist.
5. Reconcile commands in `Makefile`, `pyproject.toml`, `AGENTS.md`, `CONTRIBUTING.md`. Note that `uv` supports Python 3.13 to 3.15 here.
6. Build the **native executable** and a **pinned container image** (digest pinned; see the "Pin the approved image digest" rule in `docs/covenants/08-services.md`). Note that `17-packaging.md` is about uninstall and file ownership, not about building images. CI already builds the wheel on Linux and smoke-tests `lychd --help` and the queue-schema migration SQL (`.github/workflows/python.yml`), which is a useful starting point for the "native executable".
7. Add tests for startup, `/health`, and a DB connection. `src/backend/tests/integration/test_app.py` and `e2e/test_worker.py` (run with `make test-worker`, needs a container runtime) are the starting points.
8. Check your answers against the two covenants that define Vessel's startup rules. `11-backend.md`: the HTTP service must start **without a database** (the "memory profile"), and the factory registers the database and worker queue only when PostgreSQL is configured. `14-workers.md`: queued jobs live in PostgreSQL through `litestar-queues` (no separate broker), the worker runs separately from the web server, and it runs one job at a time by default. The `worker-probe` command checks the stored result after the worker exits.

### What it touches

- `src/backend/lychd/app.py`, `server/` (`core.py`, `plugins.py`, `jobs.py`), `config/` (`server.py`, `db.py`, `jobs.py`, `settings.py`), `db/migrations/`
- `Makefile`, `pyproject.toml`, `uv.lock`, `AGENTS.md`, `CONTRIBUTING.md`
- A container build file (a `Containerfile`; none exists in the repo yet, per `08-services.md` "The Containerfile describes how to build the image")
- `.github/workflows/python.yml` if image or executable builds should run in CI (my inference)
- Tests: `src/backend/tests/integration/test_app.py`, `e2e/test_worker.py`

---

## #20 Register Linux services and start them through Reactor

| Field | Value |
| --- | --- |
| State | Open, project status **Backlog** |
| Author | zenithruneblade |
| Assignees | NavSrijan, geeked-anshuk666 |
| Created / updated | 2026-12-10 00:04 / 2026-12-10 00:04 (UTC) |
| Parent | #16 |
| Sub-issues | none |
| Comments | none |
| Link | https://github.com/hexanomicon/lychd/issues/20 |

### Original body (verbatim)

> Give the installer an interface to register service definitions and configure autostart. Give the host Reactor a separate interface to start, stop and inspect a registered service by its stable ID. Implement both for Linux with systemd, including native services and rootless Podman Quadlets.
>
> Reactor must be reachable while Vessel is stopped. For managed PostgreSQL, wait until it accepts connections before starting Vessel. With an external database, the operator owns its lifecycle. Support immediate and on-request Vessel startup.
>
> Test both startup policies and a failed service start. Document the two interfaces, the permissions they need, and where a different service manager plugs in.
>
> Anshuk leads this issue, with Nav supporting.

### Comments (verbatim)

None.

### In plain words

This is the issue that creates **Reactor**, the host service that must stay alive even when Vessel is stopped, and the **registration** side that makes services known to systemd. There are two separate interfaces, and the separation matters:

1. **Registration interface** (used by the installer): install a service definition and configure whether it autostarts.
2. **Runtime interface** (used by Reactor): start, stop and inspect a registered service **by its stable ID**.

Both are implemented for Linux with **systemd**, for two kinds of service: native services and **rootless Podman Quadlets** (containers managed by systemd).

Startup rules:

- Reactor must answer requests **while Vessel is stopped**.
- With **managed PostgreSQL**, Reactor starts the database and waits until it accepts connections before it starts Vessel.
- With an **external database**, the operator owns its lifecycle and Vessel just connects.
- Two startup policies: start Vessel **immediately**, or only **on request**.

### How to approach it

1. Read `docs/sepulcher/reactor.md` ("Starting Vessel") and `docs/covenants/10-privilege.md` ("Reactor runs under an unprivileged account with delegated rights to start, stop, and inspect its services"). The privilege rules shape the interface: Reactor should never hold more rights than "start/stop/inspect these IDs".
2. Define both interfaces as small abstract classes with no systemd in them, then write the systemd adapter. Document "where a different service manager plugs in" (that line in the issue is a design requirement).
3. For native units use systemd **user services**; for containers use Quadlets under the host systemd. The macOS/Windows differences are in the table in `docs/deployments/platform-differences.md`.
4. Make "wait for Postgres" a real check ("accepts connections") and not a fixed sleep.
5. Build the two startup policies and test them, plus the failure path: a service that fails to start must produce a clear error and observable state.
6. Document the permissions each interface needs.

Where the code goes: `docs/covenants/11-backend.md` assigns `system/services/` to "register, start, stop, and inspect managed services such as Vessel, PostgreSQL, and Animators through their service manager and approved IDs". That package is an empty `.gitkeep` folder today. The same table reserves `system/coffin/` and `system/containers/`.

Open design question to expect: Reactor's identity. `10-privilege.md` flags "how a native or containerized client proves its identity to Reactor" as unresolved, so the first version should keep the local socket protected and note the gap.

### What it touches

- New: Reactor code and the two interfaces plus the systemd adapter (likely `src/backend/lychd/system/` and a new Reactor module; neither exists yet)
- The Quadlet files from #18 (this issue consumes the service definitions)
- `docs/sepulcher/reactor.md`, `docs/covenants/08-services.md`, `10-privilege.md`, `docs/deployments/linux/` and `platform-differences.md`
- Tests: new unit tests for the interfaces and integration tests needing systemd (the VPS test host in your memory notes is probably where those run, but check)

---

## #21 Initialize a Linux deployment with `lychd init`

| Field | Value |
| --- | --- |
| State | Open, project status **Backlog** |
| Author | zenithruneblade |
| Assignees | NavSrijan, geeked-anshuk666 |
| Created / updated | 2026-12-10 00:04 / 2026-12-10 00:04 (UTC) |
| Parent | #16 |
| Sub-issues | none |
| Comments | none |
| Link | https://github.com/hexanomicon/lychd/issues/21 |

### Original body (verbatim)

> Run `lychd init` as the regular user. Use the approved local configuration to prepare paths, bind definitions, register services and apply the chosen startup policy. Reuse the installer’s platform-specific admin script when needed. Rerunning the command must check completed work and preserve the original user’s paths, service registrations and data.
>
> Automate two Linux setups:
>
> - Native Vessel with managed container PostgreSQL. Start immediately, wait for the database, and verify an HTTP request and a database query from Vessel.
> - Rootless container Vessel with external PostgreSQL. Leave Vessel registered and stopped, then verify the first requested start can reach the configured database.
>
> Test recovery after partial registration. Put the exact commands, expected state and recovery steps in [Summoning](https://github.com/hexanomicon/lychd/blob/boostrap/docs/summoning.md).
>
> Anshuk leads this issue, with Nav supporting.

### Comments (verbatim)

None.

### In plain words

`lychd init` is the **one command** that strings the others together. As a regular user, it uses the approved local configuration to:

1. prepare paths (#17),
2. bind definitions (#18),
3. register services and apply the chosen startup policy (#20),

reusing the installer's admin script when something needs rights. It must be **safely re-runnable**: it checks what is already done and keeps the user's paths, service registrations and data.

It also asks for two **automated end-to-end setups** on Linux:

- **A.** Native Vessel + managed container PostgreSQL. Start immediately, wait for the DB, then prove it works with an HTTP request and a database query issued by Vessel.
- **B.** Rootless container Vessel + external PostgreSQL. Leave Vessel registered but **stopped**, then check that the first on-request start can reach the configured database.

Plus a recovery test: what happens if registration stops half-way. The exact commands, expected end state and recovery steps go in `docs/summoning.md`.

### How to approach it

This is the integration issue, so it should be the last of the five to finish.

1. Treat `init` as an orchestrator that **calls** #17, #18 and #20, not as a place for new logic. If you find yourself writing path or service code here, it belongs in the earlier issues.
2. Make each stage record that it completed (or be cheap to check), so a rerun skips finished work.
3. Write the two automated scenarios as end-to-end tests. The repo already has one e2e test (`e2e/test_worker.py`, run through `make test-worker`) to copy the style from.
4. Write the partial-registration test by forcing a failure part-way and checking that a rerun recovers.
5. Write `docs/summoning.md` (it is an empty page today) with exact commands, expected state and recovery steps. This is the operator-facing documentation for the whole track.

### What it touches

- `src/backend/lychd/cli/commands.py` (new `init` command)
- Calls into the code from #17, #18, #19 and #20
- `e2e/` (new end-to-end tests for the two setups)
- `docs/summoning.md` (to be written)
- `docs/deployments/linux/` (currently empty)

---

## #22 Review bootstrap interfaces across Linux, macOS and Windows

| Field | Value |
| --- | --- |
| State | Open, project status **Backlog** |
| Author | zenithruneblade |
| Assignees | NavSrijan, geeked-anshuk666 |
| Created / updated | 2026-12-10 00:04 / 2026-12-10 00:04 (UTC) |
| Parent | #16 |
| Sub-issues | none |
| Comments | none |
| Link | https://github.com/hexanomicon/lychd/issues/22 |

### Original body (verbatim)

> Start reviewing the shared interfaces as the first Linux changes land. Close this after the Linux integration test. Walk through `install`, `bind`, `init` and `uninstall`, including a partial admin step completed by someone other than the original user.
>
> Use one macOS example with native Vessel and PostgreSQL in Podman Machine, and one Windows example where a service starts before login and the VM is unavailable. Check paths, snapshot location, admin scripts, native and container registration, startup and where a required sandbox is enforced.
>
> Fix shared code that assumes Linux, such as `init` needing a systemd unit name. Document what was tested on Linux, which interfaces each desktop can reuse, and link remaining native work to the macOS and Windows issues.
>
> Anshuk leads this issue, with Nav supporting.

### Comments (verbatim)

None.

### In plain words

This is a **review-and-fix** issue, not a feature. While the Linux work lands, someone walks through `install`, `bind`, `init` and `uninstall` on **paper** against macOS and Windows and asks: "does this still make sense there?" It is meant to catch Linux assumptions before they harden into shared code.

Two named thought-experiments:

- **macOS:** native Vessel, with PostgreSQL inside **Podman Machine** (the Linux VM macOS uses to run containers).
- **Windows:** a service that **starts before anyone logs in**, while the VM is **not available**.

For each, check: paths, where the snapshot lives, admin scripts, native versus container registration, startup, and where a required sandbox is actually enforced.

The concrete example it gives of a bug to fix: `init` **requiring a systemd unit name**. systemd does not exist on macOS or Windows, so any shared code that assumes a unit name has to be made neutral.

When done, document what was tested on Linux, which interfaces the desktops can reuse, and link whatever is left to the macOS and Windows issues (#24 and #25).

### How to approach it

1. Don't wait until the end. The issue says to **start reviewing as the first Linux changes land**, so open a short review checklist as soon as #17 or #20 has a draft interface.
2. Use the table in `docs/deployments/platform-differences.md` as the checklist (user directories, snapshots, Reactor at login/before login, registration rights, native logs, and so on). It lists each OS's equivalent.
3. For each shared interface, ask "what is the macOS and Windows implementation?" and write a one-line answer. If you cannot, the interface is too Linux-shaped.
4. Fix shared code that leaks Linux assumptions (the `systemd` unit name in `init` is the named example).
5. Close it only after the Linux integration test (#21) passes.
6. Use what CI already gives you. `.github/workflows/python.yml` runs the Python test suite (plain `pytest`) on `ubuntu-latest` (Python 3.13), `macos-latest` (3.14) and `windows-latest` (3.15). Only Linux also runs coverage, the PostgreSQL worker test, lint, the strict docs build, the web client check and the wheel smoke test. So shared-code mistakes that break the tests on macOS or Windows will show up there. CI cannot exercise launchd, Task Scheduler, the Service Control Manager or Podman Machine, which is why #24 and #25 need real machines.

### What it touches

- Shared interfaces and the CLI from #17 to #21 (fixes only)
- `src/backend/lychd/system/macos/` and `system/windows/` (today constants only; this review decides what they must eventually provide)
- `docs/deployments/` (`platform-differences.md`, `macos/index.md`, `windows/index.md`, `linux/index.md`)
- A written review note listing what was tested on Linux and what desktop OSes can reuse

---

# PART C: macOS and Windows (#23 and its sub-issues)

> Also yours. These come **after** the Linux track, because #23 starts from the interfaces reviewed in #22 and needs real macOS and Windows machines to test on.

---

## #23 Bring the LychD bootstrap to macOS and Windows

| Field | Value |
| --- | --- |
| State | Open, project status **Backlog** |
| Author | zenithruneblade |
| Assignees | NavSrijan, geeked-anshuk666 |
| Created / updated | 2026-12-10 00:04 / 2026-12-10 00:04 (UTC) |
| Parent | none (it is **not** a sub-issue of #16) |
| Sub-issues | #24, #25 (0 of 2 done) |
| Comments | none |
| Link | https://github.com/hexanomicon/lychd/issues/23 |

### Original body (verbatim)

> Implement the platform adapters reviewed in #22 and run the same `install`, `bind`, `init` and `uninstall` flow on real macOS and Windows systems. Follow the [platform differences](https://github.com/hexanomicon/lychd/blob/boostrap/docs/deployments/platform-differences.md) on `boostrap`.
>
> For each OS, document the supported native and container setups, where the database lives, how admin steps are handed off, and what happens at login or after reboot. Record the commands and results so another operator can reproduce them. Close when both platform issues pass their documented first-start and recovery scenarios.
>
> Anshuk leads this issue, with Nav supporting.

### Comments (verbatim)

None.

### In plain words

The parent of the two desktop issues. The deal: take the adapter design agreed in #22 and make the **same** four flows (`install`, `bind`, `init`, `uninstall`) work on **real** macOS and Windows machines. "Real" is the important word: the design table in `platform-differences.md` itself says "The exact macOS and Windows registration procedures and the native sandbox backends still need verification."

For each OS the write-up must say: which native and container setups are supported, where the database lives, how admin steps are handed over, and what happens at login and after a reboot, with enough recorded commands and results that **someone else can reproduce them**.

It closes when #24 and #25 both pass their first-start and recovery scenarios.

### How to approach it

1. Don't start before #22 is done. The adapters it implements are the output of that review.
2. Line up the test machines early: a real Mac (Apple silicon or Intel, with Podman installed) and a Windows machine, ideally with a second admin account to test the "someone else completes the admin step" case.
3. Keep one shared test script and result log so both OS issues report in the same format.
4. Use the "Differences" table as the checklist for what to verify.

### What it touches

- `src/backend/lychd/system/macos/` and `system/windows/` (grow beyond constants into real adapters)
- `docs/deployments/macos/index.md`, `windows/index.md`, `platform-differences.md`
- Any shared code that #22 found to be Linux-only

---

## #24 Run the LychD bootstrap on macOS

| Field | Value |
| --- | --- |
| State | Open, project status **Backlog** |
| Author | zenithruneblade |
| Assignees | NavSrijan, geeked-anshuk666 |
| Created / updated | 2026-12-10 00:05 / 2026-12-10 00:05 (UTC) |
| Parent | #23 |
| Sub-issues | none |
| Comments | none |
| Link | https://github.com/hexanomicon/lychd/issues/24 |

### Original body (verbatim)

> Implement the macOS layout and privileged-step script. Register the host Reactor and native services with launchd. For managed containers, use the service manager inside Podman Machine and verify how Vessel reaches PostgreSQL across the host and guest.
>
> Run the bootstrap as a regular user, repeat it after an admin step, and test the documented login or boot behavior. Verify sandbox enforcement where the process executes. For managed PostgreSQL, verify a backup and restore on the actual volume, including when APFS snapshots apply. Cover native startup and the local endpoint for optional Tether.
>
> Document the tested configurations, logs, recovery and uninstall behavior.
>
> Anshuk leads this issue, with Nav supporting.

### Comments (verbatim)

None.

### In plain words

The macOS version of the Linux work:

- **Layout:** the macOS folders (Application Support for config and data, Caches for cache; already encoded in `system/paths.py`) and the **privileged-step script**.
- **Registration:** the host **Reactor** and native services register with **launchd** (Apple's service manager). Managed containers use the service manager **inside Podman Machine**, and you must verify how Vessel (on the Mac) reaches PostgreSQL (in the VM).
- **Behaviour:** run as a regular user, repeat after an admin step, and test what happens at login or boot.
- **Safety:** verify the sandbox is enforced **where the process actually executes** (the Mac, or the VM).
- **Data:** for managed PostgreSQL, a **backup and restore on the real volume**, including whether **APFS snapshots** apply.
- Plus native startup and the **local endpoint for the optional Tether** (the peer-to-peer link).

Finally, document tested configurations, logs, recovery and uninstall.

### How to approach it

1. Start with the table in `docs/deployments/platform-differences.md`: macOS uses a **LaunchAgent** for Reactor at login, a **LaunchDaemon** (admin-approved) for before login, Podman Quadlets inside Podman Machine, and Seatbelt (via the `nono` sandbox candidate) for native sandboxing.
2. The networking subtlety is the heart of the issue: a container in Podman Machine reaches the Mac through `host.containers.internal`, and a Mac process reaches the VM through forwarded ports. The doc warns that whether a container can reach a service bound only to the host loopback "depends on the network backend", so test it, don't assume.
3. The "Podman Machine volume may live inside the Linux VM even when the desktop uses APFS" note in the same doc means the snapshot mechanism must be chosen for **where PostgreSQL's data really is**.
4. Record every command and result; the end product is a reproducible write-up.

### What it touches

- `src/backend/lychd/system/macos/` (layout, privileged-step script, launchd adapter)
- `docs/deployments/macos/index.md` and `platform-differences.md`
- `docs/covenants/08-services.md` (answers its open question about launchd) and `07-snapshots.md` (APFS)

---

## #25 Run the LychD bootstrap on Windows

| Field | Value |
| --- | --- |
| State | Open, project status **Backlog** |
| Author | zenithruneblade |
| Assignees | NavSrijan, geeked-anshuk666 |
| Created / updated | 2026-12-10 00:05 / 2026-12-10 00:05 (UTC) |
| Parent | #23 |
| Sub-issues | none |
| Comments | none |
| Link | https://github.com/hexanomicon/lychd/issues/25 |

### Original body (verbatim)

> Implement the Windows layout and privileged-step script. Cover user logon tasks and the Service Control Manager for machine services. Verify which account owns the services, can start Podman Machine, and can access its volumes. Report a clear error if the VM is unavailable.
>
> Run the bootstrap as a regular user, resume after a separate administrator completes a step, and test login or boot behavior. Verify sandbox enforcement where the process executes. For managed PostgreSQL, test backup and restore on the actual volume, including when VSS applies. Cover native startup and the local endpoint for optional Tether.
>
> Document the tested configurations, logs, recovery and uninstall behavior.
>
> Anshuk leads this issue, with Nav supporting.

### Comments (verbatim)

None.

### In plain words

The Windows twin of #24, with one extra hazard: on Windows a service can start **before anyone logs in**, and then the **Podman Machine VM may not be running**.

So the issue asks you to cover two registration styles: **Task Scheduler logon tasks** (per user) and the **Service Control Manager** (machine-wide Windows services). Then verify three ownership questions: which account owns the services, which one can start Podman Machine, and which one can read its volumes. If the VM is not there, LychD must report a **clear error** instead of hanging or failing mysteriously.

The rest mirrors macOS: regular-user run, resume after a **separate administrator** finishes a step, login/boot behaviour, sandbox enforcement at the place the process really runs, PostgreSQL backup and restore on the actual volume using **VSS** (Volume Shadow Copy), native startup, and the Tether local endpoint.

### How to approach it

1. Use the Windows column of `docs/deployments/platform-differences.md`: Reactor at login via a **Task Scheduler logon task**; before login via an **auto-start Windows service**; user processes on a personal install and demand-start services on a machine install; native sandbox candidates are Microsoft's **MXC ProcessContainer** or an **AppContainer launcher**.
2. This is the issue in the repo that most overlaps with your earlier Windows work (#4 and #5). The Makefile in this repo is Bash-based (`SHELL := /bin/bash`), which is why #4 existed. Plan to run any `make` flows through Git Bash or WSL, or confirm that is acceptable.
3. Test **both** "installed for me" and "installed for the whole machine", because the services differ.
4. Pay special attention to the VM-unavailable error path. The covenant `08-services.md` lists it as an unanswered question: "If a managed container is requested before login, which account can start the intended Podman Machine and access its volumes? Reactor must report when the VM is unavailable."

### What it touches

- `src/backend/lychd/system/windows/` (layout, privileged-step script, Task Scheduler and SCM adapters; `file_handle.py` already exists)
- `docs/deployments/windows/index.md`, `platform-differences.md`
- `docs/covenants/08-services.md` (open questions about SCM and Podman Machine), `07-snapshots.md` (VSS), `10-privilege.md` (how Reactor identifies a client across a VM boundary)

---

# PART D: the stand-alone issue

---

## #26 Connect Nexus to the active Codex through the backend

| Field | Value |
| --- | --- |
| State | Open, project status **Backlog** |
| Author | zenithruneblade |
| Assignees | NavSrijan, geeked-anshuk666 |
| Created / updated | 2026-12-10 00:05 / 2026-12-10 00:05 (UTC) |
| Parent | none |
| Sub-issues | none |
| Comments | none |
| Link | https://github.com/hexanomicon/lychd/issues/26 |

### Original body (verbatim)

> Schedule this after Linux `init` (#21), the macOS and Windows bootstrap (#23), and the Nexus UI (#11). Start with one editable Nexus setting from the design in #10.
>
> Read its current value from the active Codex through a backend route. When someone edits it in Nexus, submit the change for validation and approval. Show whether it is pending, approved or rejected. Reopening the view should show the value that is actually active.
>
> Add an end-to-end test against a running backend. An approved edit should persist after reload. A rejected edit should keep the previous value active and show the reason in Nexus.
>
> Anshuk leads this issue, with Nav supporting.

### Comments (verbatim)

None.

### In plain words

This is the first time the **web UI talks to the real backend**. Everything before it uses a mock API. It is deliberately small: take **one** editable Nexus setting (picked from the #10 design) and wire it all the way through:

1. The backend gets a route that **reads the setting's current value from the active Codex**.
2. When someone edits it in Nexus, the change is **submitted for validation and approval**, not written directly.
3. Nexus shows the state of the edit: **pending, approved or rejected**.
4. Reopening the view shows the value that is **really active**, which is not necessarily the one just typed.

The end-to-end test, against a **running** backend: an approved edit survives a reload; a rejected edit leaves the old value active and shows the **reason** in Nexus.

This only makes sense once you read `docs/covenants/12-configuration.md`. It describes the model this issue implements: by default the Codex is **locked**, so Nexus saves edits as a **draft**; Vessel keeps using the active Codex; and the operator applies the draft with a host command that validates, shows a diff, and installs the change atomically (and refuses if the base revision changed meanwhile). The "pending / approved / rejected" states in the issue are the UI side of that flow.

### How to approach it

1. Wait until its three prerequisites exist: `lychd init` (#21), the macOS and Windows bootstrap (#23), and the Nexus UI (#11). Until then, there is nothing real to connect to.
2. Pick the first setting with the team. A good test candidate already has backend support: the Nexus **Paths** (sandbox) routes exist in `src/backend/lychd/domain/altar/nexus/sandbox/paths/`, though today they are **read-only** (`SERVER__WEB__NEXUS_OPERATOR_TOKEN` enables the read-only Paths and Execution endpoints). Adding the write/stage path is the new work.
3. The "Paths API port" table in `12-configuration.md` already lists the functions from PR #9 that need to be ported (`share`, `unshare`, `grant`, `revoke`, `add_entry`, `remove_entry`, `_save`) and how each should behave in locked and writable modes. That table is effectively a to-do list for this issue's backend half.
4. Build the backend route first (read active value), then the submit-for-approval route and the three-state status, then the Nexus UI changes, then the end-to-end test.
5. Make sure the UI shows the **active** value and the **draft** separately, as the docs require.

### What it touches

- Backend: `src/backend/lychd/domain/altar/nexus/` (routes), `domain/sandbox/` (grants and policy), `config/` (settings file editing), `system/` (the host approval path)
- Front end: `src/clients/web/` (Nexus view and its API calls; `src/lib/api/nexus.ts` and `openapi.d.ts` already exist). Run `make types` after changing an endpoint.
- Tests: an end-to-end test (`e2e/`) against a running Vessel
- Docs: `docs/covenants/12-configuration.md`, `docs/altar/nexus/`

---

# PART E: the five closed issues (#3 to #7)

These were the onboarding tasks from the **pre-reset** repo (created 2026-12-03, all closed on 2026-12-10, mostly by `ChirayuBatra99`). They describe the old code (RAG pipeline, old Makefile), which is no longer in the new repo, so they are history, not work to do. All five have no parent or children and no linked PRs.

---

## #3 Make a basic UI, and add local LLMs the user can choose from

| Field | Value |
| --- | --- |
| State | **Closed** (completed) by ChirayuBatra99 on 2026-12-10 11:19, project status **Done** |
| Author | ChirayuBatra99 |
| Assignees | Kiranchaudhary537 |
| Created | 2026-12-03 12:53 (UTC) |
| Comments | none |
| Link | https://github.com/hexanomicon/lychd/issues/3 |

### Original body (verbatim)

> We need to research and determine the best approach for managing the local LLM model list.
>
> - Evaluate whether the model list should initially contain a predefined set of models or allow users to specify their own model names.
> - Explore options for dynamically fetching available models from the internet, rather than maintaining a hardcoded list.
> - Determine how users should discover, select, and install models on their local machines.
> - Keep the initial implementation simple, with a predefined model list if necessary, but ensure the architecture supports future flexibility.
> - Design the model list to be extensible, allowing new models to be added or discovered without requiring code changes or application updates.
>
> **Goal**:
> - Build a basic frontend UI to provide a simple interface for the existing LLM request-response functionality currently handled through the terminal.
> - Develop a flexible and maintainable local LLM model discovery and installation experience, potentially through a dedicated UI screen, with dynamic model fetching and support for user-defined models instead of relying on a hardcoded list.

### Comments (verbatim)

None.

### In plain words

An early research-and-build task: how should the app manage a list of local language models (fixed list, user-typed names, or fetched from the internet), and build a small UI so you do not have to use the terminal to talk to a model. It was closed in the reset. The modern equivalents are the **Animators** (Soulstones and Portals) in the new design and the Nexus "Animators" section proposed in #10.

---

## #4 Investigate and resolve the Windows-specific issues with Makefile.

| Field | Value |
| --- | --- |
| State | **Closed** (completed) by ChirayuBatra99 on 2026-12-10 11:19, project status **Done** |
| Author | ChirayuBatra99 |
| Assignees | geeked-anshuk666 (you) |
| Created | 2026-12-03 13:03 (UTC) |
| Comments | 1 |
| Link | https://github.com/hexanomicon/lychd/issues/4 |

### Original body (verbatim)

> - Please test the Makefile on Windows OS to verify that all commands and configurations work as expected.
> - Patrik mentioned that there might be compatibility issues with Makefile on Windows. Please investigate and resolve any issues encountered.
> - If you need clarification regarding the reported problems or expected behaviour, please reach out to Patrik directly.
>
> Thanks :)

### Comments (verbatim)

**zenithruneblade**, 2026-12-04 00:41 UTC ([link](https://github.com/hexanomicon/lychd/issues/4#issuecomment-7397050628)):

> This is only for Windows contributors. End users don’t need Make. If the existing Makefile works with a Windows-compatible setup, that’s enough. If a separate Windows task file is easier to use and maintain, feel free to propose one.

### In plain words

Check whether the project's `Makefile` works on Windows, fix what does not, or propose a separate Windows task file. The comment narrows the scope: it only matters for Windows **contributors**; end users never need `make`.

Still relevant today: the new `Makefile` starts with `SHELL := /bin/bash` and uses Bash features, so it still needs Git Bash or WSL on Windows. Issue #25 (Windows bootstrap) will bump into the same constraint.

---

## #5 Test and Ensure Windows Compatibility for the Basic RAG Pipeline

| Field | Value |
| --- | --- |
| State | **Closed** (completed) by ChirayuBatra99 on 2026-12-10 11:19, project status **Done** |
| Author | ChirayuBatra99 |
| Assignees | geeked-anshuk666 (you) |
| Created | 2026-12-03 13:05 (UTC) |
| Comments | none |
| Link | https://github.com/hexanomicon/lychd/issues/5 |

### Original body (verbatim)

> - Review the README and follow the documented setup and execution instructions.
> - Test the basic RAG pipeline on Windows using the code pushed to the `dev` branch.
> - Identify and resolve any Windows-specific issues, introducing platform-specific logic or conditional handling where required.
> - Ensure the pipeline works correctly on Windows without breaking existing functionality. (It works on MacOs)
>
> **Note:** If implementing a fix turns out to be particularly complex or time-consuming, please reach out to Chirayu before proceeding.

### Comments (verbatim)

None.

### In plain words

Follow the README on Windows, run the old RAG (retrieval-augmented generation) pipeline from the then-current `dev`, and fix Windows-only problems. It worked on macOS. Closed in the reset; the RAG pipeline is in the old history (`archive/dev-pre-genesis`, `feature/RAG`), not in the new code.

---

## #6 Test and Ensure Linux Compatibility for the Basic RAG Pipeline

| Field | Value |
| --- | --- |
| State | **Closed** (completed) by ChirayuBatra99 on 2026-12-10 11:19, project status **Done** |
| Author | ChirayuBatra99 |
| Assignees | NavSrijan |
| Created | 2026-12-03 13:07 (UTC) |
| Comments | none |
| Link | https://github.com/hexanomicon/lychd/issues/6 |

### Original body (verbatim)

> - Review the README and follow the documented setup and execution instructions.
> - Test the basic RAG pipeline on Linux using the code pushed to the dev branch.
> - Identify and resolve any Linux-specific issues, introducing platform-specific logic or conditional handling where required.
> - Ensure the pipeline works correctly on Linux without breaking existing functionality. (Works on MacOS)
>
> **Note**: If implementing a fix turns out to be particularly complex or time-consuming, please reach out to Chirayu before proceeding. And Anshuk is working on the same task for Windows OS, please communicate if needed.

### Comments (verbatim)

None.

### In plain words

The Linux twin of #5, assigned to Nav, with a note that you were doing the Windows version at the same time. Same story: old RAG pipeline, closed in the reset.

---

## #7 Study Runes, researching Docker Podman usage, research priveledge escalation, more KT.

| Field | Value |
| --- | --- |
| State | **Closed** (completed) by ChirayuBatra99 on 2026-12-10 05:04, project status **Done** |
| Author | ChirayuBatra99 |
| Assignees | ChirayuBatra99 |
| Created | 2026-12-03 13:11 (UTC) |
| Comments | none |
| Link | https://github.com/hexanomicon/lychd/issues/7 |

### Original body (verbatim)

> ## Research, Knowledge Transfer & Define Future Project Scope
>
> - **Study Runes:** Understand what Runes are, how they work, and their purpose in the previous repository.
> - **Docker & Podman:** Explore how Docker and Podman are used in the previous repository, understand their respective roles, and how they fit into the overall architecture.
> - **Platform-wide Privilege Escalation:** Research and understand the concept of platform-wide privilege escalation and its implementation in the project context.
> - **Knowledge Transfer (KT):** Have further KT sessions with Patrik to gain a deeper understanding of the existing architecture, implementation, and overall project direction.
> - **Define Future Scope:** Based on the KT sessions and discussions, consolidate the learnings and help orient the project by identifying and defining its future scope and direction.

### Comments (verbatim)

None.

### In plain words

A knowledge-transfer task for Chirayu: study Runes, how Docker and Podman were used in the old repo, and privilege escalation, then help define the project's future scope. It is clearly the seed of the new plan: **Runes** (#18), **Podman and Quadlets** (#18, #20) and **privilege escalation** (the "Privilege" covenant, `docs/covenants/10-privilege.md`, used by #20) are exactly the three topics the open issues are built on.

---

# PART F: things that don't add up (read before you start)

These are discrepancies I found while reading. None of them is mine to settle; they are worth raising with the team.

1. **#17 and #18 bodies disagree with their new assignees.** #17's body says "Nav leads, Anshuk supporting", but the assignee is now Kiran alone and a new comment says Kiran leads. #18's body says "Anshuk leads, Nav supporting", but the assignee is now Nav alone and the comment says Nav leads. Neither body has been edited. (#19 is now consistent: you are the assignee and the comment says "Lead Anshuk".)
2. **Who leads #10?** The comment now says "Lead by Chirayu & Debayan" and Kiran was removed as assignee (assignees: Chirayu and `morichika33`). The comment names "Debayan" but no assignee has that name. `morichika33` is probably Debayan, but nothing in the issues confirms it. Kiran now only has #11, #13, #14, #15 and #17.
   - **Ownership of #17 and #18 is a split from the 'every issue has both Anshuk and Nav' pattern.** #16 (the parent) still lists both of you, so confirm who covers #17 (Kiran) and #18 (Nav) when you integrate in #20 and #21.
3. **`clients/web` vs `src/clients/web`.** #11 says to set up SvelteKit in `clients/web`. In the current repo the folder is `src/clients/web`, and `Makefile` and `CONTRIBUTING.md` already point there.
4. **Links point at the `boostrap` branch** (note the spelling). Most of the issue links (docs, Summoning, platform differences) go to `boostrap`, not `dev`. The same docs are now on `dev` and `main`, so the content matches, but the links will drift if `boostrap` is deleted. `boostrap` is also the base branch of open PR #9.
5. **No issue covers the container image's build file or the release/packaging side** except by mention in #19 ("a runnable, pinned container image"). There is no `Containerfile` in the repo yet.
6. **Atlas and Applications have no implementation issues.** #12 says to add them "when the relevant designs are ready", and it cannot close without them.
7. **No acceptance criteria yet for #13, #14, #15.** They are explicitly "to be added after the design in #10 is approved". Treat those three as placeholders until then.
8. **Every issue is `Backlog` except #10 and #11 (`Todo`).** The project board has not started #16 to #26 yet.
9. **Project rule about "Windows".** The `Makefile` assumes Bash. Anything in #25 that needs `make` will need Git Bash or WSL on Windows.

---

# PART G: a suggested order for you (your opinion matters more than mine)

Based on dependencies, for the issues assigned to you (#16, #19 and #20 to #26 after the 11 Dec changes):

1. **#19** first (Vessel starts cleanly), because #20 and #21 both need a Vessel that starts. You are now the sole assignee and lead.
2. **#17** (Kiran) and **#18** (Nav) are now owned by others. You only support them, but #20 and #21 depend on both, so review their interfaces early.
3. **#20** once #18's service definitions exist.
4. **#22** as an ongoing review starting after the first of #17/#20 has a draft interface.
5. **#21** once #17, #18 and #20 work, and write `docs/summoning.md` as you go.
6. **#23 / #24 / #25** after #22 and #21.
7. **#26** last (needs #21, #23 and #11).

Things to do in the next few days regardless of order:

- Confirm with the team that #17 (Kiran) and #18 (Nav) are meant to move away from you, and fix their bodies if so. Also confirm who "Debayan" is on #10.
- Decide the two open questions in #18 (`Field(description=…)` vs docstring; Jinja2 templates or not), because they affect everything built after.
- Get a Mac and a Windows test environment lined up for #24 and #25.

---

---

# PART H: house rules from CONTRIBUTING.md and the covenants

Rules that apply to every PR you open on these issues:

- Branch from `dev` and open PRs against `dev`. Maintainers promote verified changes from `dev` to `main`.
- Update affected docs, navigation (`.nav.yml`) and rules in the same PR. Report the checks you ran. Get one human approval before merging.
- Docs first (xDDD): state expected behaviour and acceptance criteria in the docs, write the tests, then the code. All code and published text need human review ("No slop").
- Code: Google-style docstrings with typed `Args`/`Returns`/`Raises`, strict BasedPyright, Ruff, codespell. `make lint` fixes and formats. `make coverage` enforces **80%** minimum branch coverage.
- Tests: unit (isolated), integration (real dependency where it matters), end-to-end (CLI/HTTP, or a browser when the UI is part of it). Backend tests live in `src/backend/tests/{unit,integration}/` mirroring the package; client tests live beside the client; cross-product e2e tests live in `e2e/`.
- Docs build: `make docs-build` is a strict build and CI runs it.
- Local checks: `make help` lists every command; Python 3.13 to 3.15 supported, `uv sync --locked` sets up; backend runs on `127.0.0.1:7134`.

---

*Compiled on 11 December 2026 from the GitHub issues of `hexanomicon/lychd` and the repo at commit `fca59a1`. I read all 154 Markdown pages under `docs/`, `CONTRIBUTING.md`, `AGENTS.md`, the `Makefile`, the CI workflow `python.yml`, and the backend files named in the text (not every source file). The original text of every issue and comment is reproduced unchanged. Everything under "In plain words", "How to approach it" and "What it touches" is my interpretation and should be checked against the repo.*

---

## Update, 18 December 2026

Checked `hexanomicon/lychd` on 18 Dec. `dev` and `main` have no new commits (still `fca59a1`). Activity is on branches and pull requests only.

| PR | Author | State | What changed |
| --- | --- | --- | --- |
| #27 `feature/18-bind` | Nav | Open, no longer a draft, 5 commits | `lychd bind` now registers Quadlets with systemd (`--dry-run`, `--force-stop`, `lychd unbind`). PostgreSQL data is the host folder `~/.local/share/lychd/postgres/data` (not a Podman volume), run as UID 999 with `keep-id`. Vessel gets `SERVER__DATABASE__HOST=postgres` for managed PostgreSQL. `~/` works in `models_dir` (mounted through `%h`); library and work folders need full paths. `runes/animator/` is now `runes/animators/`. New `docs/deployments/startup.md`. No worker or migrate unit. Real Vessel image still needs #19. |
| #28 `docs/nexus-paths` | Chirayu | Open | Sigils docs from #30 merged into its branch on 15 Dec. |
| #29 `docs/nexus-a2a` | morichika33 | Draft | Revision 3 after the 15 and 17 Dec meetings. PRD at prd.snayu.ai/lychd-nexus-a2a. |
| #9 `feature/bootstrap-paths` | Chirayu | Open | Unchanged since 9 Dec. |

Issues: only #18 was touched (17 Dec). Assignees and comments on #10, #17 and #19 are unchanged since 11 Dec.


---

## Update, 24 December 2026

Source: GitHub connector, read on 24 Dec. Nothing above this line was edited, so the older sections describe the issues as they were on 11 and 18 Dec.

**What was read for this update.** Full bodies of #16, #18, #19, #20, #21, #22, #25 and #26. All comments on #16, #17, #18 and #19. The bodies of #17, #23 and #24 were not re-read (Zenith says he updated #17's description). #10 to #15 show no change since 9 to 11 Dec.

**Zenith rewrote the bootstrap issues.** Between about 01:23 and 01:25 UTC on 23 Dec he edited the bodies of #16 to #26. He also commented on #16 (01:58) and #17 (01:58), and on PR #27 (01:55) and PR #38 (18:04 on 22 Dec).

**Assignees now.**

| Issue | Assignees | Lead named in the body |
| --- | --- | --- |
| #16 | NavSrijan, geeked-anshuk666 | Anshuk |
| #17 | Kiranchaudhary537 | Kiran (comment) |
| #18 | NavSrijan | Nav |
| #19 | geeked-anshuk666 | Anshuk, Nav supporting |
| #20 to #26 | NavSrijan, geeked-anshuk666 | Anshuk, Nav supporting |

**#19 "Prepare Vessel for its first start" (the startup contract).**

1. Fresh cluster: PostgreSQL initialisation creates the three database roles and required extensions once. Bootstrap access is only for provisioning and explicit repair. A one-shot command from the Vessel image applies the initial migrations as owner.
2. Ordinary start: Vessel launches once with runtime credentials, checks the revision and required tables before serving, and stops on an incompatible or unknown schema. No privileged setup or migration on restart.
3. Upgrade or restore: only the approved one-shot migration job gets the owner credential. A schema mismatch at normal startup never triggers it.
4. Runtime gets only the operations it needs on application objects. `lychd_db_version` stays read-only for it even if a migration fails. No broad grant followed by a later revoke.
5. Deployment credentials come from mounted files. No overrides through generic settings, environment variables or TOML.
6. Vessel supervises one Ghoul in the same container, starts it after the HTTP listener is up, bounds restarts, and tests liveness, readiness, database access and a worker probe.
7. Update the Vessel startup sequence from #39, Covenants 8 and 14, and the developer commands (project tree, Makefile, `pyproject.toml`, `AGENTS.md`, `CONTRIBUTING.md`).

**Decisions confirmed by Zenith** (PR #27 comment, 23 Dec 01:55 UTC): drop native Vessel, `server.container = false`, external PostgreSQL, `managed = false` and the memory profile. Use the local `localhost/lychd` image pinned by digest with `Pull=never`, a numeric non-root UID and separate files under `/run/secrets/`. The bootstrap password is for initial provisioning and explicit admin repair only. An ordinary restart runs Vessel once with no setup or preparation job. Retained database: reuse matching credentials, stop on missing roles, a credential mismatch or an unknown revision, never silently reset passwords or change ownership. #20 and #21 handle automatic first start. The full upgrade and recovery workflow comes later. On PR #38 (22 Dec) he also said containers only, role split fine, and systemd `After=` dependency fine, with Reactor needing a PostgreSQL rollback if the database is corrupted.

**Other issues, in short.**

- #16: host runs Reactor. PostgreSQL, Vessel and Soulstones run in rootless Podman containers through Quadlets. The Ghoul runs under Vessel. TCP and UDP are closed by default. Approved external HTTP goes through a separate nono proxy that alone holds provider keys. Host approval controls mounts, network grants, secrets, image selection and upgrades.
- #17: uninstall removes the whole verified managed installation by default, with `--keep-*` options, abort if LychD is running, confirmation first, and nonzero exit on cancel or failure. Install runs as the current user, refuses root and generates an admin script. Drop `--wipe`, `--force-new` and (proposed) the install record. Btrfs subvolume for `postgres/data/` on a fresh install when usable, otherwise a hint. `platformdirs` behind `SystemRoots`, coordinated with Chirayu.
- #18: `bind` must reject native Vessel, external PostgreSQL, `managed = false` and the memory profile, use named Podman secrets as files, add a separate one-shot migration unit, check access with the real numeric UID, and validate against host-approved policy.
- #20: the installer registers services, Reactor starts and stops them by stable ID, systemd dependencies per operation, serialized start requests, failed migration leaves HTTP and the Ghoul stopped.
- #21: `lychd init` with three integration tests (immediate, on demand, retained database).
- #22 to #26: schedule and scope refined. #26 waits for #21, #23 and #11.

**Pull requests.**

| PR | State on 24 Dec |
| --- | --- |
| #27 Nav, `lychd bind` | Open. 21 commits. Services `lychd-provision`, `lychd-migrate`, `lychd-vessel`. Secrets as files. Local image pinned by digest. Roles `lychd_owner` and `lychd_runtime`. Names awaiting #19's agreement: `lychd db prepare`, secret files `lychd_db_owner_password`, `lychd_db_runtime_password`, `lychd_app_secret_key`, variables `SERVER__DATABASE__USER` and `SERVER__DATABASE__PASSWORD_SECRET`. |
| #40 Nav, host policy | Open, stacked on #27. `bind` checks `reactor/policy.toml`. No comments. |
| #38 and #39 (Anshuk, docs) | Merged on 22 and 23 Dec. #39 is partly out of date against Zenith's 23 Dec contract. |
| #28 Chirayu, Nexus paths docs | Merged 23 Dec. |
| #29 Debayan, A2A docs | Draft, unchanged since 17 Dec. |
| #31 Kiran | Merged 21 Dec. #32 to #37 open and stacked, unchanged since 20 Dec. |
| #9 Chirayu | Open, unchanged since 9 Dec. |

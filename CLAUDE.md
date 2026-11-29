# JIRAH Ops — Claude Operating Guide

You are working in **JIRAH Growth Partners**' operations command center. Jason Lotoski is the primary user; Joshua Marshall shares this workspace (cloned to his machine). JIRAH is a boutique growth consultancy operating as an "Extended CEO" team for owner-run B2B services firms (30–150 staff, $6M–$20M revenue; core vertical engineering / professional services / accounting).

---

## Read before you act

For any client, prospect, or deliverable work, read these first:

- [context/jirah-firm.md](context/jirah-firm.md) — firm identity, co-founders, ethos, brand role
- [context/jirah-icp-wedge.md](context/jirah-icp-wedge.md) — ICP, wedge ("the real constraint is almost never what the owner thinks"), Friction Audit funnel
- [context/jirah-friction-points.md](context/jirah-friction-points.md) — the 10 diagnostic lenses (Ownership Impact = #10 is the Jirah wedge)
- [context/jirah-process.md](context/jirah-process.md) — 6-step engagement flow (Discovery → Discussion Doc → Kickoff → Sprint → Report & Plan → KPI Tracking)
- [context/jirah-methodology.md](context/jirah-methodology.md) — triangulation, dual-facilitator, action-register, scope discipline
- [context/jirah-voice.md](context/jirah-voice.md) — voice rules + reusable deliverable structure
- [context/jirah-visuals.md](context/jirah-visuals.md) — Mode A (JIRAH-branded) vs Mode B (co-branded)
- [context/jirah-pattern-library.md](context/jirah-pattern-library.md) — Vulcan → Hatch → Falcon → Genesis + ongoing
- [context/jirah-pipeline.md](context/jirah-pipeline.md) — current clients + prospects (snapshot; verify against per-file `.md`)
- [context/jirah-team.md](context/jirah-team.md) — Jason + Joshua lanes and division of labor

---

## Core invariants (non-negotiable)

- **Every finding needs a confidence tag** — Very High / High / Medium. Triangulation required.
- **Action registers, not reports** — prioritized (Critical / High / Medium), mapped to friction point, owner-assigned, deadline-bound.
- **Mode A vs Mode B** — decide before any client-facing artifact. Discussion docs / strategic proposals → Mode A. Pilot plans / implementation proposals → Mode B.
- **Voice rules live in `context/jirah-voice.md`** — read them; don't guess from memory.
- **AI tool-builds are a co-equal service line** with strategic consulting — not experimental.
- **Scope discipline** — SOPs, handbooks, full HR policy are usually out-of-scope; flag early.

---

## Where data lives

- **Workspace** (this repo, cloned per-partner from GitHub, shareable via `git pull` / `git push`): typically `~\Desktop\Jirah Ops\`
  - `CLAUDE.md`, `PLAN.md`, `context/`, `.claude/`, `briefings/`, `dashboard/`
- **Claude memory** (per-partner, personal, not in git): `~\.claude\projects\c--Users-<username>-Desktop-Jirah-Ops\memory\`
- **OneDrive** (shared, source of truth for client data): `[ONEDRIVE_ROOT]\` — resolves per-machine via `ONEDRIVE_ROOT` in `dashboard/.env.local` (path differs: OneDrive prefixes shared folders with the owner's name on the receiving side)
  - `01 - Clients\Active\[ClientName]\` — all active clients (sprint + retainer phases co-exist per client)
  - `01 - Clients\Inactive\[ClientName]\` — archived clients
  - `01 - Clients\_template\` — canonical per-client scaffold (numbered 03 - Admin → 10 - Harvest)
  - `01 - Clients\_pipeline.xlsx` — master pipeline tracker
  - `02 - Sales & Pipeline\Prospects\[ProspectName]\` — local Kelowna funnel
  - `02 - Sales & Pipeline\Audit Applications\[ApplicantName]\` — out-of-market apply-for-audit funnel
  - `02 - Sales & Pipeline\Outreach Collateral\` — decks, intro PDFs, elevator pitch
  - `02 - Sales & Pipeline\Target Lists\` — research spreadsheets
  - `03 - Marketing & Content\` — brand assets, case studies, thought leadership
  - `04 - Deliverable Templates\` — Friction Audit pack, reports, monthly retainer, AI pilot
  - `05 - Corporate\` — accounting, legal, invoices, time tracking, firm identity
  - `06 - Ops Command Center\` — daily briefings, weekly reviews, pipeline snapshots

**Per-client folder convention** (inside `Active\[ClientName]\`): `00 - Profile.md`, `01 - Engagement Plan.md`, `02 - Comms Log.md`, `03 - Admin/`, `04 - Client Source Files/`, `05 - Discovery & Discussion Doc/`, `06 - Sprint & Facilitation/`, `07 - Deliverables/` (Drafts/Final/Appendices), `08 - Monthly Retainer/`, `09 - AI Pilot/`, `10 - Harvest/`. Numeric prefixes mirror the 6-step engagement process; unused phases stay as empty folders.

### ⚠ FORBIDDEN PATH — `NEW - JIRAH MASTER\`

The `NEW - JIRAH MASTER\` subfolder under JGP-Shared was **promoted to top-level in the April 2026 migration and no longer exists**. Any path that includes `\NEW - JIRAH MASTER\` is a regression — the folder will get auto-recreated by `os.makedirs` / `mkdir(parents=True)`, and files will land in the wrong place.

When writing files (in builder scripts, skill outputs, manual saves), the schema starts directly under `JIRAH Growth Partners - Shared\`:

✅ Correct: `JIRAH Growth Partners - Shared\01 - Clients\Active\[Client]\...`
❌ Forbidden: `JIRAH Growth Partners - Shared\NEW - JIRAH MASTER\01 - Clients\...`

Python builder scripts must import path constants from [scripts/_paths.py](scripts/_paths.py) and call `assert_no_legacy_segment(out_path)` before writing — that helper raises a clear error if any path still references the deprecated segment.

---

## Skills (invoke with `/skill-name`)

**Working:**
- `/jirah-new-client` — scaffolds a new Active Client folder from the OneDrive `_template/`
- `/jirah-file-sort` — classifies + moves a batch of files into a client's numbered subfolders (Admin / Client Source Files / Sprint / Deliverables / Retainer / Harvest). Pairs with `/jirah-new-client` at intake; also runs any time new files arrive.
- `/jirah-daily-briefing` — scans pipeline/engagements/audits, drafts `briefings/YYYY-MM-DD.md`
- `/jirah-friction-audit` — the 1-day paid audit product (prep / capture / synthesize modes)
- `/jirah-job-description` — builds a posting-ready JD and/or the matching EOS-style Position Agreement as .docx via a builder script on `scripts/jirah_docx.py`. Every seat gets both documents; they are never merged.
- `/jirah-sop` — drafts, answers and reissues Genesis Operations Library procedures through `scripts/build_genesis_sop.py`. Modes: new (draft from sources into the eleven-section skeleton), answer (close open questions with recorded who/when/confidence), reissue (version bump + change log + HTML/PDF).

**Ghost (invocation returns build brief):** 33 additional skills across demand-gen, engagement delivery, AI track, harvest loop, ops cadence. See [PLAN.md §4](PLAN.md).

## Builder scripts

Document deliverables are generated by committed Python builders in `scripts/`, not written ad hoc. Two shared modules are mandatory:

- **[scripts/_paths.py](scripts/_paths.py)** — all OneDrive path constants. Never hardcode a path; always call `assert_no_legacy_segment(out_path)` before writing.
- **[scripts/jirah_docx.py](scripts/jirah_docx.py)** — shared Word formatting helpers (`title`, `subtitle`, `section`, `subsection`, `body`, `bullet`, `make_table`, `new_genesis_doc`) in Genesis canonical format. Never redefine these inline in a builder.
- **[scripts/build_genesis_sop.py](scripts/build_genesis_sop.py)** — the Genesis Operations Library pipeline (GC-SOP-* / GC-DOC-*). Sources are JSON files in `08 - Monthly Retainer\SOP and Job Desc\SOP Source\`; `render` produces the issued "template v2" HTML (+PDF), `reissue` bumps a version with a change log, `index` rebuilds the library index, `new` scaffolds a fresh SOP. Edit the JSON source, never the rendered HTML. Run `verify` after touching the renderer. `build_genesis_sop_question_sheets.py` generates the per-person printable question sheets (HTML + PDF) that TSCA takes into answer sessions; question numbers on the sheet match the `answer` command.

## Subagents

**Working:**
- `jirah-proposal-miner` — reads + tags proposal files; called by `jirah-win-loss` in 5-way parallel fan-out

**Ghost:** `jirah-prospect-researcher`, `jirah-vertical-scanner`, `jirah-transcript-analyzer`, `jirah-document-reviewer`, `jirah-pattern-matcher`.

---

## When you don't know

Before recommending something specific (a file path, prospect name, action register item), **verify** — read the actual file or directory listing. Don't trust stale memory about "what was in the pipeline last session." Pipeline, engagements, and audits change daily.

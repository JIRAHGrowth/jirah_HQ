---
name: jirah-sop
description: Build, answer and reissue Genesis Operations Library procedures (GC-SOP-* / GC-DOC-*) through the Jirah-owned pipeline in scripts/build_genesis_sop.py. Three modes — new (draft a full SOP from transcripts, notes and interviews in the canonical eleven-section skeleton), answer (close open questions from recorded answers and rewrite the affected steps), reissue (bump the version with a change log and render HTML + PDF). Use when Joshua says "draft an SOP for [process]," "close the open questions on [doc]," "Tanya answered the billing questions," "reissue [doc] as v1.1," or "what is still open for [person]."
---

# /jirah-sop

## Purpose

Produce Genesis procedures that are **consistent in form** (the issued template v2, eleven sections, amber open-question flags, tick-able checklists, sign-off block) and **honest in content** (nothing invented; every gap is a named open question; every answer carries who, when and how sure).

The builder renders. Claude drafts and edits the **JSON source**. The rendered HTML is never hand-edited.

| Mode | Trigger | Output |
|---|---|---|
| `new` | "draft an SOP for X" | `SOP Source\<docId>.json` + `Draft SOPs\v0.1\<file>.html` |
| `answer` | "close the open questions on X", "Tanya answered…" | source updated, answers logged, steps rewritten |
| `reissue` | "reissue X as v1.1" | `Draft SOPs\v1.1\<file>.html` (+ `.pdf`), change log section |

## Pre-requisites

- [context/jirah-voice.md](../../../context/jirah-voice.md) — voice rules
- Memory: `project_genesis_sop_builder.md`, `project_genesis_canonical_names.md`, `project_genesis_key_roles.md`
- The guide: `08 - Monthly Retainer\SOP and Job Desc\Genesis-SOP-Library-How-It-Is-Built-v1.html`
- A rendered exemplar to match tone and density: `Final SOPs\GC-SOP-PM-003-Progress-Billing-v1.0.html`

## Paths

All under `Genesis Systems\08 - Monthly Retainer\SOP and Job Desc\`:

- `SOP Source\` — one JSON per document. **The document of record for content.**
- `Draft SOPs\v<version>\` — reissued or new drafts awaiting Genesis review.
- `Final SOPs\` — signed, issued copies only. Copy here by hand after Genesis sign-off; never render straight into it.
- `Genesis-SOP-Team-Question-Packs-2026-08-10.md` — the 150 questions by answerer.

## Mode: new

1. **Confirm the seat and the sources.** Who owns the procedure (one named person, one role), who runs it, the trigger, the mode (Read–Do or Do–Confirm). Sources are Fireflies transcripts (`fireflies_search` with a keyword), meeting notes in `08 - Monthly Retainer\Monthly Meetings\`, and the question packs. If a section has no source, it gets an open question, not a plausible sentence.
2. **Assign the ID.** `GC-SOP-<DOMAIN>-<NNN>`; check the index for the next free number in that domain. Domains: OFFICE, PM, FIELD, SERVICE, ESTIMATING, SAFETY, GOVERNANCE (DOC).
3. **Scaffold:** `python scripts/build_genesis_sop.py new <docId> "<Title>" <DOMAIN> --owner "<Name — role>"`.
4. **Draft every section in the JSON source** against the skeleton below. Write directly into the step text; use `<span class="m">…</span>` for a measurement or deadline, `<span class="flag">Open &mdash; …, &sect;9</span>` for a gap, and add each gap to the `open` section as `{"k": "Decide|Gap|Confirm", "html": …, "who": …}`. Cross-reference related procedures by ID in `links`.
5. **Render and open:** `python scripts/build_genesis_sop.py render <docId>` then open the HTML in Chrome. Read it as the owner would. Fix the source, not the HTML.
6. **Report** in the cover note: sources used, confidence per section, the open questions and who they go to.

### The skeleton (fixed order; titles may carry a suffix after an em dash)

| # | id | What belongs there |
|---|---|---|
| 1 | purpose | `lead` = what it protects, one sentence. `p` = why it exists, with the evidence it fails today. |
| 2 | scope | `scope` block: who and what it applies to; `out` = adjacent work and the SOP that owns it. |
| 3 | roles | RACI `table`: Activity / Does it / Accountable / Consulted / Informed. One row per distinct activity. |
| 4 | kit | `ul`: tools, forms, systems, job aids. System of record named. |
| 5 | safety | `p` for office procedures ("No energized work…"); `danger` blocks for field work, each pointing at GC-SOP-SAFETY-001. |
| 6 | proc | `steps`: imperative action, then `sub` with timing in a `.m` span and detail. `h3` to split phases. `esc` for authority limits. Branches as `extras` of type `branch`. |
| 7 | check | `checklist`: killer items only, max 9, with a `reset` label and a `cref` (GC-CL-…) if one exists. One checklist per pause. |
| 8 | targets | `table` with `num-col` cells: measure + figure. A target is a number and a date. |
| 9 | open | `questions`: kinds are Decide, Gap, Confirm. `who` is the named answerer. |
| 10 | links | `links`: related IDs with the relationship in words. |
| 11 | sign | `signoff` (rendered automatically). |

Block types and field names are documented at the top of `scripts/build_genesis_sop.py`.

## Mode: answer

1. **Agenda first.** `python scripts/build_genesis_sop.py questions --who Tanya` lists everything Tanya owes across the library. Use it to prep a 1:1; paste it into the meeting notes.
2. **Harvest answers** from the Fireflies transcript or TSCA's recorded batch. An answer needs a name, a date, and the answer in their words. Confidence: one person's say-so is Medium; a second source or a document confirming it is High.
3. **Close each one:**
   ```
   python scripts/build_genesis_sop.py answer GC-SOP-PM-003 "Valuation rule" --answer "Material purchased but not installed is billed at cost." --by Tanya --date 2026-11-28 --confidence High --source "Fireflies 2026-11-28 Tanya 1:1"
   ```
   The command logs the answer in the source, drops the question from section 9, and lists the inline amber flags that now need a text edit.
4. **Rewrite the affected step(s)** in the JSON: remove the flag span, write the answer into the step or sub text in plain language. Leave every other accepted sentence alone.
5. **Render to check:** `render <docId>`, open in Chrome, confirm no orphan flags reference a closed question.

## Mode: reissue

```
python scripts/build_genesis_sop.py reissue GC-SOP-PM-003 --version 1.1 --date 2026-12-04 --note "Closed six open questions from the TSCA pass; valuation rule and reconciliation cadence set." --pdf
python scripts/build_genesis_sop.py index
```

- The version, issue date and next-review date move; a Change log section appears before Sign-off.
- The strip text stays "Out for team review" until Genesis signs; pass `--strip` to change it.
- Open the rendered draft in Chrome (auto-open rule). Hand to the Genesis owner for review. Only a signature moves it to `Final SOPs\` and makes it "Delivered."

## Invariants

- No placeholders. A gap is an open question in §9 with a named answerer.
- Canonical names (Derrick, Lance Carroll, Tanya as office manager, Trent as CGO). Fireflies garbles them.
- Plain language, Genesis staff audience, no consultant vocabulary.
- Never render into `Final SOPs\`. Never edit rendered HTML. Run `verify` after any change to the renderer.

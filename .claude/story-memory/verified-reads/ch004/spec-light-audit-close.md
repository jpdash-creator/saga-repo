# Chapter 004 — scoped light-audit closeout

**PASS — both remaining HOLD items are closed.** This recheck covers only the copy-provenance ruling and the corrected Section 1 variance note. The author’s fresh `[CONFIRM SPEC]` and the queued writes are separate steps.

| Item | Finding |
|---|---|
| **Valia’s copy provenance** | The final draft (`chapter-004-spec-draft.md:868`) and queued rulings (`chapter-004-pending-rulings.md:10,16`) both record access granted off-page, `ACA:Sapphire Ascent Academy`, and L-2 Manual Study for each holding. Basic `CMAN-BAS-HEA-001` maps to `CAZ-BAS-HEA-001` at **Practiced**; Advanced `CMAN-ADV-HEA-001` maps to `CAZ-ADV-HEA-001` at **Novice**. The existing Academy catalogue rows match (`.claude/story-memory/ledger-manuals/cultivation/kingdoms/azorion.csv:460,478`). The ruling establishes Valia’s access without changing the catalogue’s standing ENROLLED policy or inferring enrolment, a loan, or a teacher. The queued `ASKED` rows use the actual column `kingdom_manual_id` and match `cultivation/kits.csv:1`, the validator’s C-23 method/grade/status checks (`.claude/tools/manual_ledger_query.py:70,1557–1580`), and the Part 42 source and institutional-ID rules (42.7.1.1–.2, 42.11.2.2–.3, 42.16.3.2–.3). The catalogue match was checked separately: C-23 does not validate the provenance values. |
| **Section 1 variance** | The queued note (`chapter-004-pending-rulings.md:20–23`) and the Chapter’s variance record (`chapter-004-spec-draft.md:952–953`) now explicitly acknowledge that the tracked `section-1-spec.md:407` names *Watchful Restoration*. Both document its substitution with *Resolute Mending* (`CMV-ADV-HEA-001-07`), preserve the second-move beat, and queue the Section note before the Novel-Part note without rewriting either parent plan. |

`git status --short --branch` printed only `## main...origin/main`; `git rev-parse --short HEAD` printed `72de387`. No repository writes or confirmation.

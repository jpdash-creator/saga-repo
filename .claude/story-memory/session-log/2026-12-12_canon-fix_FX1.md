# Canon fix pass 2026-12-12, instance FX1 (kind DIRECT), run 2026-12-13

Source: the OPEN and NEW items of the verification logs VF01 to VF10. Log only; not canon.
Paths are under `E:\Code\saga-repo\.claude\`. `specs/` stands for `story-memory/phase-section-part-chapter-area-specs/phase-1/section-1/`.

## FIXED

### Specs
- VF03-N01, LP01-F02, LP03-F09, LP06-F04 | all 13 spec headers | Last Updated 2026-12-12 -> 2026-12-13 (the registry already reads 2026-12-13).
- VF03-N02 | specs/part-1/chapter-001-spec.md (3 body lines) | "palace complex, 2026-10-06" -> "palace complex"; the note keeps the date.
- LP01-F06 | specs/section-1-spec.md, section 7 | added one dated Open note on the light audit verdicts (v1.6, v1.9, v1.10); value OPEN-AUTHOR.
- LP04-F05 | specs/part-1/chapter-002-spec.md, the viewpoint Inherited note | added a dated pointer: the parent now plans three viewpoints in Chapter 006 and five in Chapter 008.
- LP04-F10 | specs/part-1/chapter-008-spec.md | "v0.1" dropped from the 5.0a heading; "shown" or "appeared" for Chapters 005 and 006 -> "planned"; dated Audit note added.
- VF05-N2 | specs/part-1/chapter-008-spec.md | clause on the hero-file contraction note dropped, dated.
- LP06-I01 | specs/part-1/chapter-004-spec.md | added one dated Open note on the light amendments of 2026-12-11 that change scene anchors.
- LP09-F02 | specs/part-1/chapter-009-spec.md | Light Continuity Audit "none recorded ..." -> "pending"; dated Audit note.

### Registry and index cells
- LW01-F01 | story-memory/ledger-worlds-location/_index.md | registry cells set from the file headers (2026-12-12; 2026-12-13 for the rows of aerie-palace, aerie-plateau, azorion, azure-sky-palace, gale-kingdom); header date 2026-12-13.
- LW02-F10 | ledger-worlds-kingdom-state/_index.md | azure 2026-09-29 -> 2026-12-11; saltmere, ironshore, cindervast -> 2026-12-12; header 2026-12-13.
- LF01-F02 | ledger-people-society-faction/_index.md | Concord, Redhaft, three Moon Sects -> 2026-12-12; Aster House and Wing 2026-12-13 (files edited here); header 2026-12-13.
- LF03-F02 | affiliation and civilization _index.md | cells set from the file headers; Registry C wing row 2026-12-13; headers 2026-12-13.
- LW01-F10 | ledger-worlds-location/_index.md | one line added: the further columns carry no B or L mark (Part 37 Area 2.11).

### Ledgers
- LF01-I05 | aster-house.md | patients line: added that Chapter Spec 1.1.1.004, as a plan, gives Perrin Lisle an empty bed.
- LF02-F05 | gale-kingdom-military.md | copied tally of open and closed items -> pointer to section G16.9.
- LF02-I02 | gale-kingdom-military.md (2 places) | "settled in practice" -> "settled for that plan".
- LF02-I04 | gale-kingdom-military.md | "the acknowledgment rows" -> adds "(not used on the page, see the head note of 6.11)".
- LF03-F05 | northern-accord-expeditionary-wing.md | added: the file holds no casualty roll yet; it opens at the first recorded death.
- LF03-F12 | northern-accord-expeditionary-wing.md | heading 6.6 loses "NAMED, NOT EDITED".
- LS01-F12 | max-pryce.md | register sentence worded as in gunnar-stavik.md.
- LS02-F10 | bramwell-cog.md, side _index.md | "correction record" -> "for the governance structure".
- LS06-F12 | maren-cole.md, ossian-kade.md, and the same pointer in bastion-crowe.md, bramwell-cog.md, corin-vale.md, selene-marrow.md, yun-ashvale.md | technology tier pointer -> `ledger-worlds-kingdom-state/azure-sky-kingdom.md` Section 2.
- LS06-F17 | ossian-kade.md | the KEPT inference moved into the Primary Ideology Category line.
- VF06-N1 | kellan-rothe.md | quote marked as the wording at the time of the author lock.

### Commands, agents, agent memory, tools
- LP02-F09 | commands/clean-slate.md | the Last Sync line applies to Chapter Specs only (Part 38 Rule 11.3.1).
- HA01-F12 | agents/outline-planner.md | the planner supplies the level questions; the command asks them.
- HA02-F07 | agent-memory/outline-planner (2 notes) | command writes registry rows and session-log line; Gate 2 sync record marked history.
- HA02-I01 | area-maker Tier D recipe | Why line moved below step 7.
- HA02-I03 | chapter-editor Chapter 008 note | dated note: the breath phrase predates the Directness rule.
- HA02-I07 (part) | continuity-checker and outline-planner MEMORY.md | long index lines trimmed.
- HA02-I09 | continuity-checker/reference_spec-method.md | local account path removed.
- HA02-I11 | outline-planner sync note | marked as the state before the reset of 2026-12-11.
- HA04-F03 | tools/saga_image_creator.py | docstring of build_phase_prompt: fallback for a hand run.
- HA04-F05 (comment) | tools/area_docx_creator.py | "full-width" -> "4.5 in wide".
- VF01 I-5, HA03-I03, HA03-I04 | tools/reset_story.py docstring | limits recorded (flag scope, dry-run prune, cleaned count, no own gate). No behaviour change.

### Canon manifest
- NEW-2 (VF01) | domain-map.json | three missing spaces added.
- SK04-F21 | dependency-graph.json | 20 edges added from the Area 16 tables of Parts 9 and 10 (toward 8, 11, 21, 22, 25, 31). The tables state no strength: HARD chosen for the three Part 8 edges, SOFT for the rest. The author may change either.
- SK14-F09 | skill-index.json | HARD edge added to Part 23 Area 1 (Part 22) and Part 24 Area 1 (Part 31 Area 18).
- SK13-F18 | skill-index.json | Part 22 source text -> "Faction parent civilization context from Part 21".
- SK09-F23 | skill-index.json | Part 40: Part 16 Area 17 edge on Area 1, Part 37 Area 5 edge on Area 7.
- SK08-I6 | skill-index.json | Part 6 Area 1: Part 5 Areas 11 to 16 added.

## LEFT

- Items in skills, guardrails or hero ledgers (another instance): VF01 NEW-1; VF05 LH04-F02, LH01-F08, LH04-F10, LH05-F09, N1 (includes the hero index cell); VF07 SK02-F12, SK03-I2 to I5, I6, I9, I10, I12, SK05-F13; VF08 SK06-F07, SK06-I01 to I05, I13 to I17, SK08-I1, I3 to I5, SK09-I01 to I03, I06 to I09, I11, SK10-I01, I02, I05, I08, I10, VF08-N01; VF09 SK11-F04, F11, F13, F18, F21, SK15-I01, I03, I05, I08 to I11; VF10 SK18-F10, SK17-F06, F16 to F19; VF04 LV01-I03.
- SK02-F05 | Part 39 has one Part-level table; no skill gives per-Area edges.
- SK02-F14 | line_count follows the same method on every last Area row; an appendix row would be a format change.
- SK03-I8 | no Appendix A rows for Part 8 Area 8.
- SK07-F02 (rest) | the three Part 5 graph edges are stated by the partner Parts 16, 26 and 33 (MF02 open point 5).
- SK04-F19, SK17-F04 | see QUESTIONS 1. SK06-I12, I20, SK08-I9, SK10-I12, SK16-F19 | see QUESTIONS 2.
- LW02-I02 | gap in the 5.x numbers is harmless; renumbering could break a pointer.
- LW02-I03 | the index version values differ by number, not only by form; choosing them is not a correction.
- LV01-I05 | a Kind form is a Part 37 change; adding state fields to a Kind would be new content.
- LF03-F10 | optional back-pointer.
- LF03-F11 | NOT APPLICABLE: northern-accord.md line 51 already carries the ruling of 2026-10-22.
- LS02-F11, LS07-F14 | token or code form is an author or checker choice.
- LS04-F11 | naming the districts would invent a fact.
- LS07-F12 (rest) | no registration date for the block is on record.
- VF06-N2 | left by ruling D120.
- HA02-I07 (rest) | the 70-line ledger-write note keeps lessons that still hold (D37).
- HA03-I01, HA04-F04, HA04-F06 | code changes; this instance may edit only comments and docstrings in tools. HA04-F05 (width) needs a rule change.
- Seen, not counted by the logs, left: "any Tier 4 peak domains are named in the Phase 1 technology profile" in seven side files (the kingdom-state file says no domain is above Level 3); "three members bound" (line 85) against "Four members are bound" (line 307) in northern-accord-expeditionary-wing.md.

## QUESTIONS

1. Manifest shared tables. Reading A: `guardrail-consolidated-skill-reading.md` says each Area row carries its edges, so shared Appendix A rows are repeated on every Area they name (Parts 2, 9, 29, 33 and others). Reading B: the manifest convention keeps a shared table on Area 1 only (MF01; VF08 SK10-F17 closed on it), and the guardrail sentence is amended.
2. Dependency graph scope. Reading A: the graph holds every row of the per-Part dependency tables (the tables state no strength). Reading B: the graph is a subset, and that is written into the rule.

## CHECKS

- Tools here are read, search and edit only; no shell. `json.tool`, `wc -l` and `tr` were not run.
- Line endings by search: section-1-spec.md 579 CR of 579 lines; dependency-graph.json 2549 of 2549; skill-index.json 18098 CR of 18099 lines (no final newline, as MF01 recorded).
- Manifest: a search for a trailing comma before a closing bracket and for two objects with no comma found nothing. No parser was run.
- The three edited tool files were changed in comments and docstrings only; not executed.

# /run-canon-audit 2026-12-13: instance SK19 log

- **Instance:** SK19
- **Run:** /run-canon-audit (C-10), second run, 2026-12-13, read-only
- **Lane:** CCIA and ALCA rule-facing (section A, skill instance)
- **Category:** 1 (Skills)
- **File group (read in full):** `.claude/skills/spec-story-specification-law/SKILL.md` (Part 38), plus its rows in `canon-manifest/skill-index.json` (checked by targeted read and Grep, per protocol change 3).
- **Special focus:** Part 38 against `guardrails/ledger/guardrail-story-spec-law.md`; reset and rollback rules; Audit and Settlement Notes; Check #18; `/clean-slate` against `commands/clean-slate.md`.
- **Only file written:** this log.

Path used below: `SKILL` = `.claude/skills/spec-story-specification-law/SKILL.md`.

## Findings

### SK19-F01 | Major | category 1 | STRUCTURAL: yes
- **Where:** SKILL line 1177 (Rule 10.3.8). Also at line 600 (Rule 4.2.1), 865 (Rule 9.5.3), 1006 (Rule 10.1.1), 1266 (Rule 11.1.1), 1438 (Rule 11.5.1 step 4); against lines 1070-1071, 1160 (Rule 10.3.9), 1316-1317, 1404 (Rule 11.3.7).
- **Quote:** "Pacing, which is decided in the Chapter Spec for each Area (Rule 2.3.3)" under "never stored in a Section Spec"; line 600: "No field of the Section Spec or the Novel-Part Spec carries a pacing value".
- **Wrong:** The 2026-10-07 amendment added Pacing and Word budget fields (and Scene Maps with scene pacing) to both upper specs; these rules were not amended and forbid them. Both cannot be followed. `guardrail-story-spec-law.md` line 52, `section-spec.md` and `part-spec.md` follow the new fields.
- **Same root cause:** Rule 9.6.2 (line 893), 10.4.1 step 3 (1185), 11.5.1 step 4 (1438) topic lists and the pre-fill table of Rule 11.4.1 (1413-1421) omit the new fields; illustrations 10.7 (1228-1241) and 11.8 (1486-1498) lack the Pacing and budget lines the templates require.

### SK19-F02 | Major | category 1 | STRUCTURAL: yes
- **Where:** SKILL line 364 (Rule 2.3.5e) against line 376 (Rule 2.3.9). Also at lines 241 (template), 534 (Rule 3.3.2(f)(i)).
- **Quote:** line 364: "In a `whole` Chapter the size target is one of the three figures by default"; line 376: "takes the author's standing figure: a size target of 3,000 words for each Area block".
- **Wrong:** Two different defaults for the same field (1,600/1,800/2,000 against 3,000 with a 0.72 stretch). Grep for `3,000` in `commands/`, `agents/`, `guardrails/` finds nothing, so `/chapter-spec` and the planner do not carry the standing figure (the built Section 1 Chapter Specs do).

### SK19-F03 | Major | category 1 | STRUCTURAL: yes
- **Where:** SKILL line 567 (Rule 3.6.1, whole-Chapter paragraph) against lines 576 (Rule 3.7.1) and 910 (Rule 9.7.2).
- **Quote:** line 567: "writes the Completion Record of Rule 3.7.1 in the same pass"; line 910: "The completion CONTENT is written later, at `/next-chapter` or by `/chapter-spec complete`, after the same questions".
- **Wrong:** For a `whole` Chapter (the default) the two cannot both be followed. Rule 3.7.1 requires the author questions (open items, unpaid setups, cliffhangers) before anything is written; the Gate 2 path asks none. `create-chapter.md` lines 362-370 follows 3.6.1 and cites Rule 9.7.2.

### SK19-F04 | Major | category 1 | STRUCTURAL: yes
- **Where:** SKILL line 673 (Rule 6.1.3, Critical grade) against `narration-novel-creative-flexibility-law` line 1487.
- **Quote:** SKILL: "file pair flagged for `[REVISE AREA]`, Ledger Update rolled back"; Part 28: "nothing is held: the revision's own Gate 2 reconciles the ledger over the corrected text".
- **Wrong:** Part 38 cites Part 28's Failure Mode A Critical protocol and states a ledger rollback the protocol does not have. An agent could roll ledger entries back.

### SK19-F05 | Minor | category 1 | STRUCTURAL: yes
- **Where:** SKILL line 89 (Rule 1.2.3(a)). Also at 839, 939; against 543 (Rule 3.4.1), 769 (Rule 9.1.1), 1440.
- **Quote:** "writes and edits a spec file only once the author has confirmed it" against "A `[SKIP SPEC]` at any level saves that spec as `DRAFT`".
- **Wrong:** The writer rules leave out the lawful unconfirmed write on `[SKIP SPEC]` (and the `AMENDED-PENDING-RECONFIRM` write before re-confirm). Also `chapter-spec.md` line 558 saves a skipped `revise` as `AMENDED-PENDING-RECONFIRM`, where Rule 3.4.1 says the spec stays DRAFT. The commands write it, so little practical harm.

### SK19-F06 | Minor | category 1 | STRUCTURAL: yes
- **Where:** SKILL line 89 (and 846) against lines 115 (Rule 1.4.1) and 684 (Rule 6.2.1).
- **Quote:** "No other agent, command, or audit writes to a spec file."
- **Wrong:** The closed writer list omits `/force-ledger-audit` (C-38), which Rules 1.4.1 and 6.2.1 allow to sync and roll back.

### SK19-F07 | Minor | category 1 | STRUCTURAL: yes
- **Where:** SKILL line 534 (Rule 3.3.2).
- **Quote:** "blocking findings (a)–(c), (f)(i)–(iv) and (h) must be resolved".
- **Wrong:** (e) schema and (g) derivation, which holds Chapter calendar nesting, are neither blocking nor called advisory, while the same checks block at Section (10.5.1(h), (j)) and Novel-Part (11.6.1(a), (g)). `chapter-spec.md` line 516 blocks on any FAIL.

### SK19-F08 | Minor | category 1 | STRUCTURAL: yes
- **Where:** SKILL lines 1477 (Rule 11.7.2) and 551 (Rule 3.5.2) against 772 (Rule 9.1.2) and 1445 (Rule 11.5.2).
- **Quote:** "adding, splitting, merging or dropping a Chapter entry ... take effect at once with a log line and no re-confirmation".
- **Wrong:** Rules 9.1.2 and 11.5.2 give a late entry its own `[CONFIRM SPEC]`; the general rule states no exception.

### SK19-F09 | Minor | category 1 | STRUCTURAL: yes
- **Where:** SKILL line 12 (header cross-reference) and lines 727-744 (Rule 8.2 table).
- **Quote:** "Governing Canon Parts Cross-Reference: Parts 2, 28, 30, 35, 36, 37, 39, 40, 41, 42, 44, 45".
- **Wrong:** Part 29 (the required Level Table, Rule 2.4.13) is missing from both, as are Parts 5, 14, 24, 26 and 27, on which Area-block fields rest.

### SK19-F10 | Minor | category 1 | STRUCTURAL: yes
- **Where:** SKILL line 626 (Rule 5.1.1).
- **Quote:** "chapter-grain story specification — including the persistence ... — is governed by this Part."
- **Wrong:** Garbled sentence ("Part 2 cedes to this Part ... is governed by this Part"); it cannot be parsed as written.

### SK19-F11 | Minor | category 3 (manifest, AL-9) | STRUCTURAL: yes
- **Where:** `canon-manifest/skill-index.json` line 69881 onward (Part 38 entry; Area 1 `related` ends at line 70057).
- **Evidence:** SKILL lines 737 and 741 name "Part 36 Areas 13, 15.5, 18 to 27" and "Part 44 Area 5.2".
- **Wrong:** The entry has no edge to `cultivation-battle-plausibility-law` Area 5 (Grep: no such edge in the entry) and the sampled Area 1 edges lack Part 36 Area 15; Part 45 Area 12 is carried.

### SK19-F12 | Info | category 1 | STRUCTURAL: no
- SKILL lines 431/435: Rule 2.4.13 stands before 2.4.12; line 1159: Rule 10.3.9 stands between 10.3.3 and 10.3.4; there is no Rule 2.3.5c (nothing cites it). Line 1284: the Novel-Part stamp line is vaguer than Rule 9.2.3 ("by name and reference only").

## Checks with no finding
- Frontmatter name equals folder; description matches. Canon v10.0 and Last Updated 2026-12-12 in the header.
- AL-6: Grep for the ten forbidden realm terms: no hit.
- Guardrail against Part 38 on the three kinds, statuses, reset and rollback (7.1, 7.2, 9.8), clean body and notes, and Check #18: agree (apart from F01, where the guardrail is current and the skill stale).
- `/clean-slate` as Part 38 states it (Rules 1.2.3(f), 7.1.1, 7.2.1, 9.8.1) agrees with `commands/clean-slate.md` on kept and removed content.
- Manifest rows: skill_id, part, title, output_path, area_count 11, all 11 Area anchors found; line_count checked against headings (Areas 1 to 11 agree; Area 11 counts to end of file). `related` edges sampled (Area 1), not all read: author's choice, not an unread file.
- `dependency-graph.json` and `domain-map.json`: Part 38 entries read in part (rows at lines 975-1036; domain-map 231-235).
- Cross-Part citations: verified by Grep or targeted read for Parts 2, 18, 19, 26, 28, 29, 30, 35, 36, 39, 40, 42, 44, 45, 14 and Part 41 (heading only). A spread of the numbered Rules and Areas was verified (about 80 distinct targets), not every single citation; none found broken. All internal Part 38 rule numbers cited resolve.

## Read record
READ IN FULL: .claude/skills/spec-story-specification-law/SKILL.md (1515 lines)
Also read: guardrails `_index.md`, canon-scorecard, ccia, alca, consolidated-skill-reading, domain-ownership, prohibited-creative-acts, story-spec-law; `commands/clean-slate.md` (each in full).

## FOR ANOTHER INSTANCE
- HC (commands): `clean-slate.md` step 4 says nothing of the name-status and reference-stamp rollback of Part 38 Rule 7.2.1.
- CM (manifest): `dependency-graph.json` line 998 "P30-L5 ... (at least 6 of any 10 chapters)" where Part 30 calls six a guide; line 1026 "Chapter-tier and Area-tier" range where Rule 38.5 stores the Chapter tier only; line 977 names `authority_part` 1, which has no skill.

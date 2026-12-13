# /run-canon-audit 2026-12-13: instance SK02 log

- Instance: SK02
- Run: /run-canon-audit (C-10), second run, 2026-12-13
- Lane: CCIA and ALCA rule-facing (skill instances)
- Category: 1 (Skills)
- Date: 2026-12-13
- File group: `E:\Code\saga-repo\.claude\skills\character-behavioral-synthesis-law\SKILL.md` (Part 39), Areas 23 to 50, Appendix A and Appendix B. Lines 1 to 30 read for frontmatter and version lines. SK01 reads the earlier Areas.
- Manifest rows: `canon-manifest/skill-index.json`, Part 39 entry, Areas 23 to 50 plus `area_count` (targeted reads and Grep, protocol change 3).
- Part-level checks: closing audit note, Cross-Part Dependency Table (Area 50), Master Option Code Index (Appendix B).
- Mode: read-only; this log is the only file written.

## Findings and reading record

Paths below: P39 = `.claude/skills/character-behavioral-synthesis-law/SKILL.md`; P37 = `.claude/skills/ledger-schema-law/SKILL.md`; P43 = `.claude/skills/character-evolution-law/SKILL.md`.

READ IN FULL: P39 lines 3191 to 7148 (Areas 23 to 50, Appendix A, Appendix B, Index Totals), plus lines 1 to 32. Targeted only, for cross-reference: P39 lines 170 to 248.

### Findings

**SK02-F01 | Major | cat 1 | P39:5246 | STRUCTURAL: yes**
Evidence: "that break is a Canon Amendment matter (Area 49), not a drift event."
Against P43:59 (Rule 43.2.1.2): "A change to an immutable needs the author's explicit ruling and a recorded reason, for every tier." (P43:33 also: nothing recorded is permanently locked.)
Wrong: Rule 39.35.1.1 says an immutable moves for no trigger and can break only by Canon Amendment; Part 43, Part 39 Area 44.1 (P39:6166) and the guardrails let it evolve on an ordinary author ruling. Area 49's amendment classes (P39:6409) name no class for a character's immutable either.

**SK02-F02 | Major | cat 1 | P39:6115 | STRUCTURAL: yes**
Evidence: "No rendered behavior contradicts a registered Signature without a Section 12 drift entry authorizing it"
Also at: P39:6123 (20-10, "absent from the register"), P39:6106.
Wrong: an `[EVOLVE]` ruling writes an Evolution Entry in Section 14 and leaves Section 11 unedited, with no Section 12 entry required (P39:6203, P43:104). Check #20 as written never reads Section 14, so a later Area showing the ruled behaviour fails 20-2 (or 20-10).

**SK02-F03 | Minor | cat 1 | P39:6189 | STRUCTURAL: yes**
Evidence: "The author rules which; the checker never assumes."
Also at: P39:6081 (Rule 39.42.5.2), P39:5710 (Rule 39.40.2.4), P39:6198.
Wrong: these state that the author rules, with no carve-out, while Area 44.1 (P39:6166) and Rule 43.2.1.1 give Tier C and D rulings to the checker with no question.

**SK02-F04 | Minor | cat 1 | P39:5876 | STRUCTURAL: yes**
Evidence: "**Off-Register Allowance (L36-OFFREG):** [value] — used this Section: [Yes/No]"
Also at: P39:5938 (the value is Living); P37:298 and P37:321.
Wrong: the Part 37 Area 2.1 template omits the "used this Section" field and lists only "paid on the page at" as Living in 11.3. P39:5803 says Part 37 governs and the difference is to be raised.

**SK02-F05 | Minor | cat 1 | P39:5986 | STRUCTURAL: yes**
Evidence: "**Code Status:** [Registered YYYY-MM-DD | Not yet registered]"
Wrong: commands (`next-area.md:187,196`, `chapter-spec.md:268`, `create-chapter.md:169`) and ledgers (`ledger-worlds-location/barley-halt.md:79`) use a third value, "None, by the author's ruling", which neither Area 41.4 nor Part 37 defines.

**SK02-F06 | Minor | cat 1 | P39:6470 | STRUCTURAL: yes**
Evidence: "A.1 is complete in form; A.2 to A.6 show Signature sets and sample entries only."
Wrong: A.1's Origin cells (P39:6480-6491) carry only `L34-CLASS`; Area 41.1 (P39:5864) and Area 38 require all four L34 codes per Signature (CLASS, STATUS, KNOWN, END). The worked example teaches an incomplete form.

**SK02-F07 | Minor | cat 1 | P39:6563 | STRUCTURAL: yes**
Evidence: "`L10-SILENCE-10` becomes `-06` silence as refusal, Provisional."
Wrong: `-06` is "Answers a question with silence when the answer would be a lie" (P39:1850); silence as the person's refusal form is `-07` (P39:1851).

**SK02-F08 | Minor | cat 1 | P39:6012 | STRUCTURAL: yes**
Evidence: "Section 11 is populated in full at registration. Partial registration is allowed"
Wrong: Rule 39.41.5.1 states both in consecutive sentences; "populated in full" cannot be applied as written.

**SK02-F09 | Minor | cat 1 | P39:6428 | STRUCTURAL: yes**
Evidence: "## Area 50 — Cross-Part Dependency Table" (no Part 45 row)
Also at: P39:12 (header cross-reference list omits 44 and 45).
Wrong: Part 45 Rule 45.11.3.2 (`cultivation-situational-combat-law/SKILL.md:304`) ranks moves by the "Part 39 behavioural code", and Area 50 does not record the relation.

### Checks that passed

- Frontmatter name equals folder; version line Canon v10.0, 2026-12-12; no closing audit note (Rule 39.49.5: the file carries no change log).
- Area numbering 23 to 50 without gap or duplicate; Layer `Lnn` = Area nn+4 holds; header dimension counts match the catalogs (291, of which 288 live).
- Appendix B: 3,137 catalog rows = 2,851 options + 286 `-99` slots, both as the Index Totals say; the non-10 counts (L01, L14, L30-ANCHOR, L34, L36-CONTRA) match.
- Appendix A option codes checked against catalog text (all Signature codes and most drift codes); one mismatch (F07). A.7 codes: form, open Layers, order and token count (21) agree with Rules 39.3.5.2 to 39.3.5.5; PSM meanings agree with Part 29.
- Cross-Part citations verified by heading or rule Grep: about 55 of about 60 distinct citations in the range (Parts 2, 3, 5, 6, 16, 17, 18, 19, 26, 27, 28, 29, 31, 36, 37, 38, 40, 41, 43). Internal Rule 39.x citations pointing outside my range: 22 verified to exist.
- Commands named by Rule 39.41.6 exist and cite the rollback or superseded table.
- AL-6: no forbidden realm term anywhere in the file (Grep of the whole file).
- AL-9: Part 39 entry `area_count` 50, `output_path` right; Areas 23 to 50 anchors match the headings and `line_count` matches for 23 to 49 (row 50 counts to end of file, appendices included). `related` edges sampled on the rows of Areas 41 to 43 and 50 by targeted read; not every edge read (protocol change 3). `dependency-graph.json` Part 39 edges and `domain-map.json` entry agree with Area 50.

### Unread

None of my file group.


# /run-canon-audit 2026-12-13: instance CM01 log

- Instance: CM01
- Lane: CCIA with AL-9, and the CCIA docs-page check
- Category: 3 (Canon manifest and docs)
- Date: 2026-12-13
- Mode: read-only audit. The only file written is this log.
- File group (under E:\Code\saga-repo\.claude\):
  - canon-manifest\dependency-graph.json (read in full)
  - canon-manifest\domain-map.json (read in full)
  - canon-manifest\ledger-architecture-map.json (read in full)
  - canon-manifest\skill-index.json (top-level structure by Grep plus samples; per protocol change 3 the edges are not read one by one)
  - docs\index.html (read in full)

## Progress and findings

Guardrails read: _index.md, canon-scorecard, ccia, forced-read-discipline, prohibited-creative-acts, domain-ownership, authority-tier-system, command-law.

### Read record
- READ IN FULL: .claude/canon-manifest/domain-map.json (272 lines)
- READ IN FULL: .claude/canon-manifest/ledger-architecture-map.json (163 lines)
- READ IN FULL: .claude/canon-manifest/dependency-graph.json (2549 lines)
- READ IN FULL: .claude/docs/index.html (1568 lines, four chunks)
- skill-index.json (88,041 lines): structure and samples only, per protocol change 3 (not an unread-file finding)

### Verified clean
- 44 skill folders and 44 skill-index entries, one each; all output_path values correct; all canon_version 10.0 (44 of 44).
- area_count: 762 summed, 762 Area objects in the index, and equal to the `## Area N` headings per skill (template headings excluded).
- 13,562 related edges: every "consolidated" name is a real skill; every relation is HARD or SOFT; no Area number above the target skill's area_count.
- Title and line_count samples (Parts 2, 3, 4, 45) match the headings.
- Domain map: 45 rows, Parts 1 to 45 once each; Tier 0 rows 28, 29, 36, 39 agree with the tier guardrail; sampled claims (16 location tiers, SCL-16, AFF-14, CCT-20, 14 item Types, 79 weapon types, 2,837 manuals, thresholds) hold.
- Ledger map: its 22 folder rows equal the 22 ledger-* folders on disk and the Part 37 Area 4 registry.
- Docs page: 48 command cards for 48 files, 5 agent cards for 5 files; command codes agree with command law; agent model, effort, tools and memory agree with frontmatter.
- AL-6: no forbidden realm term in canon-manifest/ or docs/.

### Findings

CM01-F01 | Minor | cat 3 | .claude/docs/index.html:1459 (also 1445 to 1455)
Evidence: "Deletes all written Areas in the current Chapter only"
The /reset-chapter and /reset-phase cards are behind their commands: they omit the mandatory commit-or-copy question (reset-chapter.md step 1, reset-phase.md step 1) and the area-scorer step that removes the density scores (step 4 of each; the pills show continuity-checker only). /reset-chapter also takes a named Chapter (default current), and the card shows no argument.
STRUCTURAL: no

CM01-F02 | Minor | cat 3 | .claude/docs/index.html:989 (also 1507)
Evidence: "On confirm: overwrite the file pair via authorized scripts"
revise-area.md step 4 first moves the old pair into _archive, never deleting it; the card omits this. The /restore-archive card lists /revise-chapter but not /revise-area as a source of archive folders (restore-archive.md line 10 names it).
STRUCTURAL: no

CM01-F03 | Minor | cat 3 | .claude/docs/index.html:280
Evidence: "<b>11</b><span>Human-only destructive commands</span>"
11 commands are human-only, but one of them, /next-phase, destroys nothing (its own card is an advance card); 10 are destructive.
STRUCTURAL: no

CM01-F04 | Minor | cat 3 | .claude/docs/index.html:559
Evidence: "Never resolves a conflict itself — surfaces it via <code>AskUserQuestion</code>."
The continuity-checker has no AskUserQuestion tool (the same card's tool list, line 530); it reports to the orchestrating command, which asks.
STRUCTURAL: no

CM01-F05 | Minor | cat 3 | .claude/docs/index.html:1224 (also 1219)
Evidence: "Read the current position, the written Areas of the current Chapter and the last completed Chapter"
load-canon.md step 4 reads the Area window (previous written Area and the earlier Areas of a continuing scene) and the last completed Chapter's Areas, not every written Area of the current Chapter.
STRUCTURAL: no

CM01-F06 | Minor | cat 3 | .claude/canon-manifest/dependency-graph.json:584 (first dependent_part 37 edge)
Evidence: skill ledger-schema-law Area 7: "| Part 14 → Part 37 | Distance from key reference points (CMS), travel range fields | HARD |"
The graph has no edge with dependent_part 37 and authority_part 9, 10, 14, 15, 25 or 29, although Part 37 Area 7 (SKILL.md lines 2322, 2323, 2333, 2337, 2346) lists those dependencies (Part 38, line 2344, is held only as the edge 38 on 37). Lower severity taken: advisory map; Part text governs.
STRUCTURAL: yes (manifest)

CM01-F07 | Info | cat 3 | .claude/canon-manifest/dependency-graph.json:749
Evidence: "Universal - recorded once in source, applies to all Parts 2-34"
The universal Part 1 governance edge exists for Parts 2 to 34 only (Parts 37 and 38 have own Part 1 edges); Parts 35, 36 and 39 to 45 have none. Part 1 has no skill in the repo, so nothing steers.

CM01-F08 | Info | cat 3 | .claude/canon-manifest/ledger-architecture-map.json:157
Evidence: "ledger_folder": "ledger-character-hero, ledger-character-villain, ledger-character-side, ledger-character-monster (Section 14, Evolution Entries)"
A 23rd row that is not a folder (comma-joined names); a consumer counting rows gets 23 against 22 folders.

### FOR ANOTHER INSTANCE
- CG01: guardrail-forced-read-discipline.md line 23 says the three manifest files are "about 2,800 lines together"; they are about 2,984 (the line says the figure changes, so trivial).

### Tool note
Several ripgrep searches timed out at 20 seconds and were rerun narrower. No file of the group is unread.

### Counts
Critical 0, Major 0, Minor 6, Info 2.

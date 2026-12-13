# /run-canon-audit 2026-12-13 (second run): instance SK18 log

- Instance: SK18 (section A, skill instance)
- Lane: CCIA and ALCA rule-facing
- Category: 1 (Skills)
- Date: 2026-12-13
- Mode: read-only audit; this log is the only file written.
- File group (each SKILL.md read in full; manifest rows in `canon-manifest/skill-index.json`):
  - `.claude/skills/narration-novel-thematic-law/SKILL.md` (Part 36, Tier 0)
  - `.claude/skills/ledger-schema-law/SKILL.md` (Part 37)
- Extra checks:
  - Part 37: Ledger Folder Registry (Area 4) against the folders on disk; templates of Areas 2 and 3; thresholds against `guardrail-ledger-schema-law.md`.
  - Part 36: Cardinal Sins, Vitality Sins, Check #16 and Check #19 dimensions against `guardrail-tier0-narrative-quality.md`.
- Manifest note: `skill-index.json` is about 88,000 lines; rows are checked by targeted reads and Grep (title, anchor, line_count, a sample of `related` edges), not by reading every edge. This is the protocol's method, not an unread file.

## Read

READ IN FULL: .claude/skills/narration-novel-thematic-law/SKILL.md (1750 lines)
READ IN FULL: .claude/skills/ledger-schema-law/SKILL.md (2398 lines)

## Findings

### SK18-F01 | Major | Category 1 | STRUCTURAL: yes
- File: `.claude/skills/ledger-schema-law/SKILL.md:991` (also 1012, 1015, 1062, 1083, 2340, 2341)
- Evidence: "**Weapon Type:** [Sword / Ranged / Siege / Hybrid / other — Part 33]" and "**Weapon Grade (Part 33):**"; "**Vehicle Grade (Part 32):**".
- Wrong: the Weapon and Vehicle templates (Areas 2.9, 2.10) name fields and value lists their owning Parts do not have. Part 33 classifies by type codes T-KIN to T-VEC (Area 2.1), WS-I to WS-VII, configuration codes and tier bands; it has no "Weapon Grade". Part 32 uses paradigm bands, SC-I to SC-VII and configuration codes; it has no "Aerial / Ground / Aquatic / Space" types and no "Vehicle Grade" (Grep: both "Grade" fields exist only in Part 37). "Authorization Level Required (Part 33 Area 11)": authorization is Part 33 Area 10.1. The template has no WS Class field, which `ledger-technology-weapon/_index.md:13,32` uses. No weapon or vehicle file exists yet, so the first one made would be filled with invented values.

### SK18-F02 | Minor | Category 1 | STRUCTURAL: yes
- File: `narration-novel-thematic-law/SKILL.md:405` (also 685-688, 679)
- Evidence: line 405 "Where the spec does not ... an unanchored unit is not a Check #16 FAIL"; line 686 "A criterion not met is likewise reported ... never FAILs the dimension."
- Wrong: ambiguity on a missing `[SENSORY ANCHOR REQUIRED]` anchor. Line 405 implies a required-but-missing anchor FAILs; 16-A says no criterion ever FAILs (it names this one); 16.1 (line 679) says a spec-conformance breach still FAILs. Part 38 Rule 6.1.1(d) only lists it. Taken as Minor because the miss is shown to the author by either route.

### SK18-F03 | Minor | Category 1 | STRUCTURAL: yes
- File: `narration-novel-thematic-law/SKILL.md:679` (also 788, 790, 968)
- Evidence: "Gate 1 Post-Draft Audit (§9.2)"; "displayed within the §9.3 Gate 1 POST-DRAFT AUDIT canonical display block".
- Wrong: broken reference. No skill, guardrail or command holds a §9.2 Gate 1 section or a §9.3 display block; Part 36's own 9.2 and 9.3 are sensory-channel sections. Lower of Minor/Major taken: the result-line formats are given in full in Part 36, so no output goes wrong.

### SK18-F04 | Minor | Category 1 | STRUCTURAL: yes
- File: `narration-novel-thematic-law/SKILL.md:825` (also 989)
- Evidence: "Re-run the full **24**-check audit on the revised prose".
- Wrong: stale against the Author ruling of 2026-10-18 (`guardrail-audit-gate-law.md`, "Re-audit after fixes": fixes-only re-audit after local fixes). The guardrail's item 8 covers "re-audited" or "re-run clean" wording, not a demand for a full run. The guardrail wins.

### SK18-F05 | Minor | Category 1 | STRUCTURAL: yes
- File: `narration-novel-thematic-law/SKILL.md:130` (also 142, 853, 761)
- Evidence: "The Area is the written unit of the novel"; "reads the earlier Areas of the scene from the stored Area files".
- Wrong: since 2026-10-07 a Chapter may be built whole, the default for a new spec (Part 38 Rule 2.3.8), with no Area files, and Check #10 is replaced by the word band. Part 36 says nothing of it. `guardrail-audit-gate-law.md` Whole-Chapter Gate 1 covers the run, so it steers little.

### SK18-F06 | Minor | Category 1 | STRUCTURAL: yes
- File: `ledger-schema-law/SKILL.md:104` (also 2258, 2262)
- Evidence: "the three shortened names `ledger-named-items/`, `ledger-named-moves/` and `ledger-society-information/`".
- Wrong: number given two ways. Line 2262 says `ledger-manuals/` also carries the author's shortened name; line 2258 says "Three folders".

### SK18-F07 | Minor | Category 1 | STRUCTURAL: yes
- File: `ledger-schema-law/SKILL.md:24` (against lines 3 and 10)
- Evidence: "the exact Markdown schema templates active under this Part — eleven of them".
- Wrong: the frontmatter and Domain line say "twenty-three active" templates.

### SK18-F08 | Minor | Category 1 | STRUCTURAL: yes
- File: `ledger-schema-law/SKILL.md:1213`
- Evidence: "| Technology Scale Reference ... | Part 8/35 |".
- Wrong: Part 35 is Content Density Law and governs no technology entry; the Area 3.5 template (line 1551) does not list Part 35.

### SK18-F09 | Minor | Category 1 | STRUCTURAL: yes
- File: `ledger-schema-law/SKILL.md:2380` (also 2374, 2386, 2392)
- Evidence: "Area 3 catalogs the twelve non-entity-file ledger types".
- Wrong: false. Areas 3.1 to 3.7 and 3.10 have entity files; only 3.8, 3.9, 3.11 and 3.12 do not (line 1222). The same A.2 to A.5 tables list "§Areas 1 to 10" with a relation while saying "No Area-level dependency", and the manifest records each as an edge (ten per Area row of Areas 1, 3, 4, 6).

### SK18-F10 | Minor | Category 1 | STRUCTURAL: yes
- File: `ledger-schema-law/SKILL.md:298` (also 321, 2281)
- Evidence: "**Off-Register Allowance (L36-OFFREG):** [value]".
- Wrong: Part 39 Area 41.1 (lines 5876, 5938) adds "used this Section: [Yes/No]" to this field and marks it Living; Part 37's 11.3 lacks it and names only "paid on the page at" as Living. Part 37 governs on a schema conflict, so the value would never be written.

### SK18-F11 | Minor | Category 1 | STRUCTURAL: yes
- File: `ledger-schema-law/SKILL.md:2032-2037`
- Evidence: "| # | Area Ref | Trigger Event | Trait | From | To | Permanence | Authority | Date |".
- Wrong: Part 39 Area 41.3 says a sentient monster carries the full Section 11 and 12 content; the Area 3.10 template gives only the non-sentient Section 12 (no Drift Count, Immutable Core, Class, Reversion Condition, Deferred or superseded tables) and has no sentient form. Sentient monsters are barred in Phase 1 save one exception, so Minor.

### SK18-F12 | Info | Category 3 | STRUCTURAL: yes
- File: `.claude/canon-manifest/skill-index.json:69206` (to 69388)
- Evidence: all 27 Part 36 Area rows read `"related": []`.
- Note: Part 36 has no Cross-References appendix, but it cites many Parts (Areas 6, 15, 22 to 27) and the dependency graph records Part 36 relations. 27 of the 32 empty rows in the file are Part 36's.

## Checks and results

- Forbidden realm vocabulary (AL-6): Grep of both files, 0 hits.
- Frontmatter `name` equals folder name, both; descriptions match the Parts.
- Area numbering: Part 36 Areas 1 to 27 and Part 37 Areas 1 to 7 (with 1.5a, 3.1 to 3.12, 2.1 to 2.11) have no gap or duplicate.
- Part 37 Area 4 registry: 22 rows; 22 `ledger-*` folders on disk; names match. Every template Areas 2 and 3 promise is present. Thresholds (C-1 to C-3, M-1 to M-3, L-1, L-2, F-1, V-1, O-1 to O-6, D-1), the 22-type count and the 14 item Types agree with `guardrail-ledger-schema-law.md`.
- Part 36 against `guardrail-tier0-narrative-quality.md`: twelve Check #16 dimensions, Check #19 elements and halves, the Friction Floor guide of three, 16-G/16-H/16-I force: agree.
- Manifest (AL-9): both skills' `skill_id`, `part`, `title`, `output_path`, `area_count`, Area numbers, titles, anchors and line_count match the files. Part 37 edge targets sampled (Part 3 Areas 1 to 10) exist. `domain-map.json` entries for Parts 36 and 37 agree. `dependency-graph.json` names Parts by number; its Part 36 and 37 notes were sampled by Grep, not all read.
- Cross-citations verified: Part 36 about 75 distinct (all the numbered Part 2, 13, 29, 38, 39 rules it cites, plus a spread of Area cites to Parts 3, 5, 11, 12, 17, 18, 22, 24, 25, 26, 27, 28, 30, 33); Part 37 about 140 distinct (the numbered Rules of Parts 16, 18, 19, 39, 40, 41, 42, 43 it cites in the main, and an Area spread of Parts 11 to 17, 20 to 23, 28, 32, 33). Not every Area cite was verified.

## FOR ANOTHER INSTANCE

- `skills/spec-story-specification-law/SKILL.md`: Rule 10.3.8 says the Section Spec never holds Pacing; Rule 10.3.9 gives each Novel-Part entry a Pacing line (Part 38 owner).
- `guardrails/audit/guardrail-audit-gate-law.md:23`: "Gate 1 — Post-Draft Audit (Area 9)" points at no identifiable Area (guardrail owner).

## Result

COUNTS: Critical 0, Major 1, Minor 10, Info 1. NOT READ: none.

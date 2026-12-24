---
last_used: 2026-12-23
---
# Gate 2 Post-Write Audit — Chapter 003, *The Lone Banner*

**Position:** Starward Saga → Phase 1, *The Roots of Becoming* → Section 1, *Azure Sky and Gale* → Novel-Part 1, *The Two Mornings* → Chapter 003, *The Lone Banner* · **1.1.1.003**  
**Lane:** Continuity Checker, checkpoint **3 of 3**, read-only.  
**Verdict: PASS — 0 Post-Write Audit FAILs in the pinned written pair.** Both files match, and every Area and the Chapter total are in band. This is the audit-lane result, not final Gate 2 closeout. No repository edits, commits, or PR.

## Block A — Completeness Indicator

| Narrative position (tentative, advisory) | As written |
|---|---:|
| Areas in Chapter 003 of Part 1 | **6 of ~6** |
| Chapters in Part 1 of Section 1 | **3 of ~9** |
| Parts in Section 1 of Phase 1 | **1 of ~4** |
| Sections in Phase 1 | **1 of ~8** |

Counts are as written or begun, not claims that the Part, Section, or Chapter registry sync has closed. The Chapter registry still shows **CONFIRMED / 0/6** on the pinned commit; the written pair has six Area blocks, and the ledger/spec-sync lane owns the status change. Sources: Chapter Spec §§2, 5; Novel-Part Spec L31–176; Section Spec L51–135; registry L90–109; Part 2 Rule 8.2.3; Part 30 L112.

| Carry-forward / merger | Result |
|---|---|
| Written path, header, markers, breaks, text parity and size | **PASS** — 6 Areas in S8–S10, 220 matching body entries, 10,364 prose words. |
| Dates and prior written position | **PASS** — Opening is *Year 1246, Ulenor, Nuvil, Day 8* (PD −19), the relayed Gate 1 line and Chapter Spec L23–25; the only later date is *Year 1247, Ilovany, Nuvil, Day 2* (PD 2). Both are Nuvil under Part 41 Rule 41.3.2.2. Chapter 002 closes at PD 3 (preceding Markdown L268 and live calendar L66, L225, L238). The Chapter 003 opening is a flashback; Area 04 is the specified cut to another thread, so returning to PD 2 is informational, not a clock regression or a FAIL (Part 41 Rules 41.5.4.1, 41.6.1.2–3). |
| Scene and thread handoff | **PASS** for the post-write shape. The Scene Map (L127–135) calls for S8 raid (01–03), S9 Court work (04), and S10 round/report (05–06). Written Chapter 003 does not resume the preceding village scene in place. The day-two Court segment closes the Day 1 finding (Markdown L284); the report leaves the route leak unconfirmed and records the decision not to notify Gale yet (L418, L436, L452–454), followed by Valia leaving (L456–460). |
| Gate 1 carry-forward | **PASS — 0 FAILs verified in attached Gate 1 reports** (`gate1-24-check-report.md`, `gate1-flow-report.md`, `check21-evolve-proposals.md`). Optional flow notes stay as-is. Q21-1 **Crowe** (`bastion-crowe.md` §14 Entry 3, §11.6, §12) and Q21-2 **THE READINESS** (`azure-sky-kingdom-state.md:251,276` Living note + marker cross-reference) are both ruled **[EVOLVE]** by the author (2026-12-23) and confirmed in `check21-evolve-proposals.md`. |
| Conduct rulings | Lower Road **None** verified directly at `lower-road.md` L112–114. Caravan crew **None** is session-log-only per the relayed author ruling; no collective ledger write is requested from this lane. |
| **Ledger obligation** | **pending merge** — ledger/spec-sync lane owns the two §21 evolution entries, *Level Swipe* registration (Markdown L170; Chapter Spec L883, `MV-BAS-SAB-012-01`), Chapter date segments/rollups/current position and the remaining batched hand-offs. No discharge claimed. |
| CDL-2 block | **Pending scorer/orchestrator merge** — one Chapter-level block; this lane does not generate or verify a score. |

## Block B — Tier Scope Brackets

```text
TIER SCOPE BRACKET (tentative, non-binding): Section 1 (1.1) undeclared | reason: plan list is the guide; list length 4 (information only)
TIER SCOPE BRACKET (tentative, non-binding): Novel-Part 1 (1.1.1) undeclared | reason: plan list is the guide; list length 9 (information only)
TIER SCOPE BRACKET (tentative, non-binding): Chapter 003 (1.1.1.003) 5–7 Area blocks | rationale: Six Area blocks are planned in three scenes (the raid, the Court at its work, the round and the report); the range leaves room for one block to join another or to divide | last readjusted: spec-build
```

**Six observed, inside the advisory 5–7 band.** See Part 2 Rules 9.10.1–3 and 9.13.2 (L1271–1296, L1319–1322), Part 38 Area 5, and Chapter Spec L86–94. No Section or Novel-Part bracket is inferred from its plan list.

**Closeout boundary:** The command's orchestrator merges all three lanes before the final graph refresh and changed-files AI pass. Neither is a write by this read-only checkpoint. The branch was already checked out at the requested commit and remained clean.

## Checkout
~~~text
$ git rev-parse HEAD
1dd6b720b8f4e7adc90c6f6c14b0238249a8875a
$ git status --short
$ git log -n 4 --oneline --stat
1dd6b72 Write Chapter 003: The Lone Banner
 .../part-1/Chapter 003 - The Lone Banner.docx      | Bin 0 -> 290069 bytes
 .../part-1/Chapter 003 - The Lone Banner.md        | 460 +++++++++++++++++++++
 2 files changed, 460 insertions(+)
f81710c Record the lower road's settled code status
 .claude/story-memory/ledger-worlds-location/lower-road.md |  2 +-
 canon-graph/graph.json                                    |  4 ++--
 canon-graph/lookup/areas.tsv                              |  1 -
 canon-graph/lookup/names.tsv                              |  1 -
 canon-graph/lookup/parts.tsv                              |  1 -
 canon-graph/report.json                                   | 14 +++++++-------
 6 files changed, 10 insertions(+), 13 deletions(-)
bb03af8 Merge pull request #6 from jpdash-creator/devin/1798036845-chapter-003-spec
aa4e452 Clarify what Roke learns during the ambush
 .../phase-1/section-1/part-1/chapter-003-spec.md                      | 2 +-
 canon-graph/graph.json                                                | 4 ++--
 2 files changed, 3 insertions(+), 3 deletions(-)
~~~

## Canon-graph discovery (not authority)
Searched: `create-chapter|continuity-checker|1\.1\.1\.003|chapter[ -]003|the lone banner|lower-road\.md|guardrail-forced-read-discipline|guardrail-audit-gate-law|skill-index\.json`. The exact matches, including source-path backlinks, are indexed below.
- `canon-graph/lookup/commands.tsv`: 283 matched rows. First-column keys matching the brief (or Lower Road entity keys): `/create-chapter`.
- `canon-graph/lookup/agents.tsv`: 224 matched rows. First-column keys matching the brief (or Lower Road entity keys): `continuity-checker`.
- `canon-graph/lookup/files.tsv`: 421 matched rows. First-column keys matching the brief (or Lower Road entity keys): `.claude/agents/continuity-checker.md`, `.claude/canon-manifest/skill-index.json`, `.claude/commands/create-chapter.md`, `.claude/guardrails/audit/guardrail-audit-gate-law.md`, `.claude/guardrails/audit/guardrail-forced-read-discipline.md`, `.claude/story-memory/ledger-worlds-location/lower-road.md`, `.claude/story-memory/phase-section-part-chapter-area-specs/phase-1/section-1/part-1/chapter-003-spec.md`.
- `canon-graph/lookup/checks.tsv`: 195 matched rows.
- `canon-graph/lookup/names.tsv`: 646 matched rows. First-column keys matching the brief (or Lower Road entity keys): `Lower Road`, `The Lower Road`.
- `canon-graph/lookup/rules.tsv`: 75 matched rows.
- `canon-graph/lookup/parts.tsv`: 7 matched rows.
- `canon-graph/lookup/codes.tsv`: 623 matched rows. First-column keys matching the brief (or Lower Road entity keys): `chapter_ref 1.1.1.003`, `chapter_ref 1.1.1.003.01`, `chapter_ref 1.1.1.003.02`, `chapter_ref 1.1.1.003.03`, `chapter_ref 1.1.1.003.04`, `chapter_ref 1.1.1.003.05`, `chapter_ref 1.1.1.003.06`.
- `canon-graph/lookup/areas.tsv`: 356 matched rows.

## Checkpoint 3: fresh manifest and guardrails
| Source | Text lines | LF count | Parsed count | Verified blob |
|---|---:|---:|---|---|
| `.claude/canon-manifest/domain-map.json` | 272 | 272 | 45 domain entries | `036233a8f39c684e6f8b190839f171135ec563a8` |
| `.claude/canon-manifest/ledger-architecture-map.json` | 163 | 162 | 23 ledger entries | `ab07f4c179e75e50cec60d9cb6ae6f2f8a86f94b` |
| `.claude/canon-manifest/dependency-graph.json` | 3837 | 3837 | 548 dependency edges | `43dff182cf5c71c364464d8a4b1175417f036c8d` |
| `.claude/canon-manifest/skill-index.json` | 117353 | 117352 | 44 skill entries; 762 Area rows | `077a29c05f63cfd135ee057038e1b5fdc97bc2b6` |

Both counts are shown where EOF has no trailing LF. Skill-index full parse was requested; applicable Part rows: Part 2 L2–623, Part 30 L82672–83024, Part 35 L90812–91410, Part 38 L94025–96511, Part 39 L96512–104605, Part 41 L107699–109752, Part 43 L113686–114452. No Gate 1 notes or previous coverage served as a cache hit. The last completed Chapter 002 revision record has an empty `gate2_changed_ledger_paths` array.

`unresolved.tsv` has 2 lines and no Chapter 003 row. Its only finding points to Chapter 001 spec line 571 (Part 1 Area 5).

Manual Ledger validator (exit 0):

~~~text
INFO C-29 cultivation/moves/*/EAR.csv: EAR: Support share 9% is below the Secondary target 15%

== validate summary ==
root: /home/ubuntu/repos/saga-repo/.claude/story-memory/ledger-manuals
files read: 804   weapons: 79   generic+personal manuals: 4358   moves: 39990   kingdom rows: 6209   characters: 24   kit rows: 41
INFO cultivation axis: files read 1044   disciplines with files 65/65   manuals: 2837   moves: 26785   kingdom rows: 3484   kit rows: 13   characters-ext rows: 0
INFO cultivation stock files absent: 0 manuals files, 0 moves files (of 520 each expected)
INFO cultivation file absent: cultivation/characters-ext.csv
problems by check: INFO C-29 x1
checks not implemented by the tool: C-22 (registered rows) and the C-10 per-grade default comparison
RESULT: 0 FAIL, 1 INFO
~~~

## Written pair: independent verification
Novel-Part directory listing (all top-level entries):

~~~text
Chapter 001 - The Capital Waking.docx
Chapter 001 - The Capital Waking.md
Chapter 002 - The Well at First Light.docx
Chapter 002 - The Well at First Light.md
Chapter 003 - The Lone Banner.docx
Chapter 003 - The Lone Banner.md
~~~

No `chapter-003/` or separate `area-NN.*` exists. Both paths match the confirmed name-chain and Chapter reference.

Authorized builder check (exit 0; provisioned Python 3.12.16, python-docx 1.2.0):

~~~text
PASS  Chapter Header Block present (md and docx): both files open with it
PASS  opening date line follows the header block: md and docx: Year 1246, Ulenor, Nuvil, Day 8
PASS  scene breaks agree: md 5 '---', docx 5 '*   *   *'
PASS  Area markers: md one per Area block in order, docx none: md markers 01, 02, 03, 04, 05, 06; docx markers 0
PASS  no 'Area N' title line: md 0, docx 0
PASS  chapter header values agree: phase, section, part and chapter
PASS  body text and structure agree: Markdown 220 entries, DOCX 220 entries
result: PASS
~~~

- Markdown: 58,150 bytes; 460 lines; blob `7f9bcf8989e5179300474ac8151d68194efde7e1`.
- DOCX: 290,069 bytes; 227 total main-document paragraphs, 225 non-empty; blob `87403efa39b0c1f0a893964d2006694956382e06`. Parsed independently with `zipfile` and `xml.etree.ElementTree` from `word/document.xml`.

Five-tier Chapter Header Block (with Markdown divider shown separately; no Phase or Section epigraph in either format):
~~~text
Markdown:
   1  # STARWARD SAGA
   2  ## Phase 1 — The Roots of Becoming
   3  ## Section 1 — Azure Sky and Gale
   4  ## Part 1 — The Two Mornings    <!-- MANDATORY — Part 28 Area 18 -->
   6  # Chapter 3 — The Lone Banner    <!-- MANDATORY — Part 28 Area 18 -->
   8  ---
DOCX:
   2  STARWARD SAGA
   3  PHASE 1 — THE ROOTS OF BECOMING
   4  SECTION 1 — AZURE SKY AND GALE
   5  PART 1 — The Two Mornings
   7  Chapter 003 — The Lone Banner
~~~

| Element | Markdown lines | DOCX paragraphs (1-based) |
|---|---|---|
| Date: *Year 1246, Ulenor, Nuvil, Day 8* | 12 | 8 |
| Date: *Year 1247, Ilovany, Nuvil, Day 2* | 240 | 119 |
| Body breaks (excludes Markdown header divider at L8) | 76, 144, 238, 318, 390 | 39, 72, 118, 157, 192 |
| Intra-scene skips (Area 04 / S9) | 268, 290, 308 | 133, 144, 153 |
| `<!-- AREA 01 -->` | 10 | None |
| `<!-- AREA 02 -->` | 74 | None |
| `<!-- AREA 03 -->` | 142 | None |
| `<!-- AREA 04 -->` | 236 | None |
| `<!-- AREA 05 -->` | 316 | None |
| `<!-- AREA 06 -->` | 388 | None |

All six markers are standalone with blank lines on both sides, in ascending order. Neither file has an `Area N` title line. The five visual body breaks reflect three planned scenes and three same-scene POV handoffs, excluding the opening divider; the three S9 time skips are separate.

**220 matching body entries in order.** Independent comparison after normalizing separators, inline emphasis and whitespace: 210 prose paragraphs, 2 date lines, 5 body breaks, 3 time skips. No mismatch.

| Area | Markdown prose-span bounds¹ | Prose words | Band |
|---|---|---:|---|
| 01 | 14–72 | 1,831 | 1,650–2,160 |
| 02 | 78–140 | 1,707 | 1,650–2,160 |
| 03 | 146–234 | 1,816 | 1,650–2,160 |
| 04 | 242–314 | 1,679 | 1,650–2,160 |
| 05 | 320–386 | 1,661 | 1,650–2,160 |
| 06 | 392–460 | 1,670 | 1,650–2,160 |
| **Total** | | **10,364** | **9,900–12,960** |

¹ Inclusive first/last prose line, not continuous prose. Counted whitespace-delimited tokens containing a word character after removing emphasis syntax and excluding headers, date lines, Area markers, and break/skip marks. Counts agree with the relayed Gate 1 figures. Body punctuation scan: 0 em dashes, 0 en dashes, 0 prose double hyphens; header punctuation and structural separators/comments excluded.

## Spec, registry, and lower-road evidence

`.claude/story-memory/phase-section-part-chapter-area-specs/phase-1/section-1/part-1/chapter-003-spec.md` — blob `8be18bb9b34ebb434fa4bbaea79d5ec6728fee5b`

~~~text
  12  ## 1 — Chapter Header Block
  13  
  14  **Name-Chain:**
  15  - Phase 1 — The Roots of Becoming (locked, Part 30 Locked Canon)
  16  - Section 1 — Azure Sky and Gale (locked, Part 30 Locked Canon)
  17  - Novel-Part 1 — The Two Mornings
  18  - Chapter 003 — The Lone Banner
  23  **Calendar Window (inside the Novel-Part window; dates plus Phase Day, Part 41 Area 4):**
  24  Present time: Year 1247, Ilovany, Day 2 (Phase Day 2), weekday Nuvil (Part 41 Area 3): one day, the day after Chapter 001's morning, and the same Day 2 that Chapter 002 spends in the mill yard and the lane. One dated flashback comes before it: Year 1246, Ulenor, Day 8 (Phase Day -19), weekday Nuvil, twenty-one days before the Court's morning (Phase Day 0 is Year 1246, Ulenor, Day 27, Part 41 Rule 41.2.1.4). The flashback lies before the Novel-Part, Section and Phase windows, which Part 41 allows for a flashback (Rules 41.5.4.1 and 41.6.1.3, reading R3); its ledger Kind reads flashback and the story clock does not move for it. Areas 01 to 03 are one scene on the flashback day, from the last light to dusk. Areas 04 to 06 fall on Day 2: Area 04 from the first road traffic to the hour before mid-morning, and Areas 05 and 06 at mid-morning. The story clock stands on Phase Day 3 from Chapter 002, so Area 04, a cut to another thread, steps back one day inside this Chapter's own window; Part 41 Rule 41.6.1.2 reports that step as information and never as a failure. In the whole build the Chapter prints the 1246 date line once at the top, the Day 2 line at the start of the Area 04 scene, and no line for the Area 05 and 06 scene (Rule 2.4.12). Valia is 33 and Varys is 35, as their ledgers hold. Every present-time line reads as the present; the flashback line reads as a flashback.
  25  
  69  **Build mode:** whole
  70  **Chapter pacing:** Medium (the Areas run Fast, Fast, Fast, Slow, Medium, Medium: three fight Areas, the first full rendering of the Court, then the round and the report, which are talk)
  71  **Chapter size target (words):** 18,000 (the sum of the six Area size targets, 3,000 each; each Area draft is written at no more than 72 percent of its target, about 2,160 words, so the finished Chapter lands at or a little under 12,960 words and not below 9,900; 72 percent is the cap and not the aim, and an Area over its cap blocks at Gate 1, so the writer aims a little under 2,160 words for each Area. If a scene runs short, the scene is rushed, never the speech trimmed to fit and never a fight made poor)
  86  ## 2 — Chapter-Level Tier Scope Bracket Range (authoritative backing store — Part 38 Rule 38.5)
  87  
  88  *Tentative low–high range; advisory-in-force per Part 2 Area 9 (never a stop/fill condition;
  89  calibration, not correction). This block is the authoritative source the Tier Scope Brackets
  90  and Part 28 Rule 18.7 Position Header ranges read from while this spec is active.*
  91  
  92  | Tier | Range (low–high) | Rationale (one line) | Last readjusted (ref) |
  93  |---|---|---|---|
  94  | Areas in this Chapter | 5–7 | Six Area blocks are planned in three scenes (the raid, the Court at its work, the round and the report); the range leaves room for one block to join another or to divide | spec-build |
 127  ### 5.0 — Scene Map
 128  
 129  *One scene for each run of Area blocks, as the plan stands: Areas 01 to 03 are one scene on the flashback day, Area 04 is one scene, and Areas 05 and 06 are one scene. The scene numbers continue those of Chapters 001 and 002, which hold S1 to S7, so this Chapter's scenes are S8 to S10. A scene carries the date line of its day only where its day differs from the scene before it. A break shows before each scene and wherever the same scene changes viewpoint (Rule 2.4.12).*
 130  
 131  | Scene ID | Area blocks | POV sequence | Scene arc | Scene pacing | Scene word budget | Visible break before | Runs in from / out to | Join state at each Area seam |
 132  |---|---|---|---|---|---|---|---|---|
 133  | S8 | 01-03 | Ansel Roke (Area 01), Hadric Stoll (Area 02), Elowen Tregear (Area 03), the viewpoint changing between Areas | A fight in three views. Opening: the caravan's file in the narrow under its paired banner, the raiders come out of the Skyvein Forest and the first rank reaches the head guards (Area 01). Exchanges: the company takes the head wagons while the guards give ground, Rask gives his order, the leak is shown small (Area 02). Turn: the patrol's horn and its arrival, the line set at the rear wagons, two low raiders fall to the Captain while the picket holds the gap on level terms with the rear squad (Area 03). End: Rask, who has been casting behind the rear squad, has his company draw back, his one stroke ends it and he breaks off on his own signal; three dead on the road (two guards and a carter), a clerk and the guard-captain gravely hurt, some of the patrol hurt, the head chests gone, one half of the banner fallen (Area 03) | Fast | 9,000 (cap of 6,480 at 72 percent; the draft aims a little under) | yes (before Area 01); also before Area 02 and before Area 03, because the viewpoint changes | none | Area 01 to 02: the caravan's file stands in the narrow below the lower ford, wagons nose to tail, a ditch on one side and the edge of the Skyvein Forest on the other; the raiders have come out of the forest and the first rank of the company stands on the road with hafts out of their sacking; the head guards are under the first blows, one guard is down, the alarm horn has sounded once; Ansel Roke is at the head; clerks and carters are under the wagons or on the seats; the light is going and breath clouds hang; nobody on the road knows who they are; no time passes at the seam. Area 02 to 03: the company holds the head wagons and the guards have given ground to the first wagon; the patrol's horn has answered and Wulfric Rask has counted it, eight, and ordered the head held and the third wagon taken; the patrol is a short run away; the leak (the list, the clamp, the man glimpsed once) is known only to the raiders' side; both halves of the banner still fly; no time passes at the seam |
 134  | S9 | 04 | Valia (Area 04) | The Signet Court's working morning in five duties: the yard door and a treatment, the credit said in passing, the table and the closing of Chapter 001's finding, the bench and the first clean slips, the note to Aalia sealed | Slow | 3,000 (cap of 2,160 at 72 percent; the draft aims a little under) | yes | none | not applicable (one-block scene) |
 135  | S10 | 05-06 | Valia (Area 05), Ossian Kade (Area 06) | The standing round: three updates, each closed by the code's question, then the crates go out and boots sound on the span; the three arrive and Kade reports in three slots with confirmed and unconfirmed items named, the Court asks how the raiders knew, Varys rules that Gale is not told yet, Valia leaves for the kingdom hospital, and the question stays open | Medium | 6,000 (cap of 4,320 at 72 percent; the draft aims a little under) | yes (before Area 05); also before Area 06, because the viewpoint changes from Valia to Kade | none | Area 05 to 06: the three updates are done and the two crates are going out by the yard door; Isolde Farrow still holds one report that is the Grand Marshal's to give; the table is clear but for the record desk; Valia stands at the head of the working table, the dais unused; boots have stopped at the span door, where Ossian Kade, Bastion Crowe and the king stand; the time is late mid-morning on the same day; no time passes at the seam |
~~~

`.claude/story-memory/phase-section-part-chapter-area-specs/_index.md` — blob `e37daa5f70f27c908c32aa7e4c4bce01c209ac28`

~~~text
  90  ### Section Specs
  91  
  92  | Spec File | Ref | Status | Spec Ver | Last Updated | Coverage |
  93  |---|---|---|---|---|---|
  94  | phase-1/section-1/section-1-spec.md | 1.1 | CONFIRMED | v1.10 | 2026-12-23 | 0/4 Novel-Parts; 2/29 Chapters |
  95  
  96  ### Novel-Part Specs
  97  
  98  | Spec File | Ref | Status | Spec Ver | Last Updated | Coverage |
  99  |---|---|---|---|---|---|
 100  | phase-1/section-1/part-1/part-1-spec.md | 1.1.1 | CONFIRMED | v1.11 | 2026-12-23 | 2/9 Chapters |
 101  | phase-1/section-1/part-2/part-2-spec.md | 1.1.2 | CONFIRMED | v1.0 | 2026-12-15 | 0/6 Chapters |
 102  
 103  ### Chapter Specs
 104  
 105  | Spec File | Ref | Status | Spec Ver | Last Updated | Coverage |
 106  |---|---|---|---|---|---|
 107  | phase-1/section-1/part-1/chapter-001-spec.md | 1.1.1.001 | COMPLETED | v1.3 | 2026-12-23 | 4/4 Areas |
 108  | phase-1/section-1/part-1/chapter-002-spec.md | 1.1.1.002 | COMPLETED | v1.2 | 2026-12-23 | 5/5 Areas |
 109  | phase-1/section-1/part-1/chapter-003-spec.md | 1.1.1.003 | CONFIRMED | v1.3 | 2026-12-23 | 0/6 Areas |
~~~

`.claude/story-memory/ledger-worlds-location/lower-road.md` — blob `c4b122da53fedb08fedf16b3057b790c4a0af2ed`

~~~text
 110  ---
 111  
 112  ## Collective Behavior Code (Part 39 Layer L19) (B/L)
 113  
 114  **Code Status:** None, by the author's ruling. No conduct imposed by the road is established.
~~~

## Source coverage record
All listed tracked sources verified `HEAD:<path> == :<path> == git hash-object --no-filters -- <path>`. Ranges are inclusive, one-based. Direct source inspections that consume entire files are listed as full; graph search is routed; DOCX covers main-document paragraphs, not package metadata. The validator’s CSV counts above are tool input coverage, not individual continuity-source certifications.

| Path | Blob SHA | Inclusive coverage | Use |
|---|---|---|---|
| `.agents/skills/source-command-create-chapter/SKILL.md` | `d6ede3cffd6d40080c712b39b6a31fe44fb682e5` | 1–10 | Command discovery |
| `.claude/agents/continuity-checker.md` | `8ee50c0ba9fa043449b3d17605634800626df4c1` | 1–815 | Role and checkpoint 3 |
| `.claude/canon-manifest/dependency-graph.json` | `43dff182cf5c71c364464d8a4b1175417f036c8d` | 1–3837 | Fresh full JSON parse; live rows used for routing |
| `.claude/canon-manifest/domain-map.json` | `036233a8f39c684e6f8b190839f171135ec563a8` | 1–272 | Fresh full JSON parse; live rows used for routing |
| `.claude/canon-manifest/ledger-architecture-map.json` | `ab07f4c179e75e50cec60d9cb6ae6f2f8a86f94b` | 1–163 | Fresh full JSON parse; live rows used for routing |
| `.claude/canon-manifest/skill-index.json` | `077a29c05f63cfd135ee057038e1b5fdc97bc2b6` | 1–117353 | Fresh full JSON parse; live rows used for routing |
| `.claude/commands/create-chapter.md` | `e18676c3246097e168aad8c2f663072746988562` | 1–464 | Whole-Chapter command, notably steps 7–8 |
| `.claude/guardrails/_index.md` | `dd9790eb916b8ed9cb13bb75ab067e887fcdcfef` | 1–139 | Guardrail routing |
| `.claude/guardrails/audit/guardrail-audit-gate-law.md` | `4ca81a6fb1cf37572797e6ad12b1b8dbde66419e` | 1–415 | Gate 2 and Block A/B lane ownership |
| `.claude/guardrails/audit/guardrail-forced-read-discipline.md` | `fe0d6b1efb6bab0a7698729110a15d5de11aaa38` | 1–217 | Fresh manifest and coverage law |
| `.claude/guardrails/commands/guardrail-plan-then-auto-execution.md` | `b06be86a54de348b35da4b6db7d49ebc8e055cce` | 1–141 | Command prerequisite |
| `.claude/guardrails/ledger/guardrail-story-spec-law.md` | `155fafec287f08dcbc1336675ca3894f26d60c09` | 1–70 | Spec and as-built ownership |
| `.claude/guardrails/tools/guardrail-authorized-scripts-only.md` | `4182eaa79f63774a6505f7772722dcda36c5fe87` | 1–93 | Authorized writer and readback |
| `.claude/guardrails/tools/guardrail-canon-graph.md` | `5cdecc9db05727af2507ce2f9debec3a82339fa6` | 1–102 | Lookup and orchestrator closeout law |
| `.claude/skills/character-behavioral-synthesis-law/SKILL.md` | `9b68a2c20a863d19185f9e8f1aa8546f1ebe5c7b` | 1–7152 | Part 39 conduct and Check #21 hand-off |
| `.claude/skills/character-evolution-law/SKILL.md` | `11363b9c61e117074bd1f2eb2eed0127c1d29035` | 1–214 | Part 43 evolution hand-off |
| `.claude/skills/narration-content-density-law/SKILL.md` | `00280b0efa728d029c15d42b2debd8b2f867e3b5` | 1–603 | Part 35 score boundary |
| `.claude/skills/narration-novel-book-structure-law/SKILL.md` | `fdc20da4cd300a5b2744becf55b845679a1dbd4a` | 1–1506 | Part 2 output, position and brackets |
| `.claude/skills/narration-novel-macro-story-law/SKILL.md` | `8eb326e0e9f1b8792960e784e455cba43c96eccd` | 1–886 | Part 30 Phase 1 section count |
| `.claude/skills/spec-story-specification-law/SKILL.md` | `aad442f7e201a88f8c3171d32cb50c47bb54f2f5` | 1–1520 | Part 38 bracket backstore and sync |
| `.claude/skills/worlds-calendar-law/SKILL.md` | `3ae378da2f07d862cb6407a10a5ca722fc3b8257` | 1–485 | Part 41 date segments and carry-forward |
| `.claude/story-memory/ledger-worlds-calendar/_index.md` | `770a3870ca20e35f5e6e34bfc6ba62c3e693f6dc` | 1–249 | Whole live ledger; current position and 002 segment rows |
| `.claude/story-memory/ledger-worlds-location/lower-road.md` | `c4b122da53fedb08fedf16b3057b790c4a0af2ed` | 1–114 | Whole source for lower-road author ruling |
| `.claude/story-memory/phase-section-part-chapter-area-specs/_index.md` | `e37daa5f70f27c908c32aa7e4c4bce01c209ac28` | 1–116 | Confirmed live chain and count baseline |
| `.claude/story-memory/phase-section-part-chapter-area-specs/phase-1/section-1/part-1/chapter-003-spec.md` | `8be18bb9b34ebb434fa4bbaea79d5ec6728fee5b` | 1–926 | Full active confirmed Chapter Spec; structural rules and carry-forward |
| `.claude/story-memory/phase-section-part-chapter-area-specs/phase-1/section-1/part-1/part-1-spec.md` | `88cda62a620934fb37509d996e41926dd097407f` | 1–745 | Novel-Part name/header, Chapter plan list, closing hand-off |
| `.claude/story-memory/phase-section-part-chapter-area-specs/phase-1/section-1/section-1-spec.md` | `bf26fa63be40a05c8454d7a6c927ea378b76bfa4` | 1–583 | Section name/header and confirmed four-entry plan list |
| `.claude/story-memory/verified-reads/ch002/2026-12-23-chapter-002-revise.json` | `79de47eb179bc1ca3f94e9932ca62d3f410cfc92` | 1–1630 | Last completed Gate 2 revision provenance; changed ledger paths empty, no cache used |
| `.claude/tools/area_docx_creator.py` | `14f09b147c398167fa20816759b3659f7b579cd6` | 1–1737 | Builder dependency; ornaments and inline formatting |
| `.claude/tools/area_md_creator.py` | `ea0b20f5b2dcd3fa857c2737a7479b77f91e4488` | 1–593 | Builder dependency |
| `.claude/tools/chapter_builder.py` | `0523267432ed2d470bd067578e9aa0f4fdd3dcff` | 1–1064 | Builder check and word-count convention |
| `.claude/tools/manual_ledger_query.py` | `3d4b70f450a801ba4bef6a2b716788affef2e442` | 1–2752 | Manual Ledger validator |
| `.claude/tools/requirements.txt` | `9e77225903690570e949b42b268797c8e1e4d9f4` | 1–17 | Declared python-docx dependency |
| `AGENTS.md` | `14c59069da20fabcf4964716e833bca97cd470a5` | 1–28 | Repository instructions |
| `canon-graph/lookup/agents.tsv` | `dcfef30c74eab2d4145106d81f34ad78c76644b5` | 224 matched lines; exact locations in lookup evidence TSV | Lookup hits only |
| `canon-graph/lookup/areas.tsv` | `c09e338162a0f07a43defd730f1caf2df493fc93` | 356 matched lines; exact locations in lookup evidence TSV | Lookup hits only |
| `canon-graph/lookup/checks.tsv` | `a615c79a562c9d9ab69a52de898ae7d826110740` | 195 matched lines; exact locations in lookup evidence TSV | Lookup hits only |
| `canon-graph/lookup/codes.tsv` | `6b35efd87afafc8bec7cf749711428a75dd7385a` | 623 matched lines; exact locations in lookup evidence TSV | Lookup hits only |
| `canon-graph/lookup/commands.tsv` | `96341d5a736afb66e8c15f0449baa75cd86c7741` | 283 matched lines; exact locations in lookup evidence TSV | Lookup hits only |
| `canon-graph/lookup/files.tsv` | `aef9ee3c5bba97e371ee541ce9e964f209ee48a6` | 421 matched lines; exact locations in lookup evidence TSV | Lookup hits only |
| `canon-graph/lookup/names.tsv` | `b579db7a6050bb277c512583caffce3d8bedd258` | 646 matched lines; exact locations in lookup evidence TSV | Lookup hits only |
| `canon-graph/lookup/parts.tsv` | `f376dc8bb0690815639175fe9cad2a2fc66f6c6f` | 7 matched lines; exact locations in lookup evidence TSV | Lookup hits only |
| `canon-graph/lookup/rules.tsv` | `fb0245f0938ce76c194742944bc2bb0f21e84d04` | 75 matched lines; exact locations in lookup evidence TSV | Lookup hits only |
| `canon-graph/unresolved.tsv` | `2b1912e645641e006eb9885d83323fa105c8b847` | 1–2 | Current unresolved-reference inventory |
| `projects/novel-starward-saga/phase-1/section-1/part-1/Chapter 002 - The Well at First Light.md` | `ec5e63e100b6d95005dce70bb215b3b778172c34` | 1–310 | Preceding Chapter as written; last scene and carry-in |
| `projects/novel-starward-saga/phase-1/section-1/part-1/Chapter 003 - The Lone Banner.docx` | `87403efa39b0c1f0a893964d2006694956382e06` | 1–227 | Full DOCX main-document paragraphs (1-based); not text line numbers |
| `projects/novel-starward-saga/phase-1/section-1/part-1/Chapter 003 - The Lone Banner.md` | `7f9bcf8989e5179300474ac8151d68194efde7e1` | 1–460 | Full written Markdown; independent content/structure scan |
| `.claude/story-memory/ledger-character-side/bastion-crowe.md` | `733cbf53a223b77adb2a0b8091dd964d8f5ffc64` | 1–964 | Crowe trigger and baseline; only for pending handoff |
| `.claude/story-memory/ledger-character-side/_index.md` | `41070c22ec6d1f62666c3cbaa6dd008144f12e50` | 1–364 | Tregear’s Tier C registry |
| `.claude/story-memory/ledger-people-society-faction/azure-sky-kingdom-state.md` | `8670cf7fe38694c5bd664bdc9ad20338677cd0d1` | 1–734 | THE READINESS baseline; only for pending handoff |
| `.claude/story-memory/ledger-named-moves/_index.md` | `ad0ef933e89b237569d34e5560abd42d646aedf7` | 1–173 | Live registry search for Level Swipe, not a discharge |

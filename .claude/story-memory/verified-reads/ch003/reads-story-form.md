---
last_used: 2026-12-23
---
# Chapter 003 Grounding Report — Story Form (`1.1.1.003`, *The Lone Banner*)

**Base:** `main` at `bb03af8086fb99f356bdd438ce4e81bb968ca0d9` (clean working tree; read-only lane, zero repo edits).
**Graph lookups:** `canon-graph/lookup/parts.tsv` (`Part 2`, `Part 6`, `Part 28`–`30`, `Part 35`–`36`, `Part 38`–`39`, `Part 41`–`45`), `names.tsv` (`Level Swipe`, `The Lone Banner`, `Ansel Roke`, `Hadric Stoll`, `Elowen Tregear`, `Valia`, `Ossian Kade`), `files.tsv`, `rules.tsv`, `checks.tsv`. All decisions made from direct current-source reads.

---

## 1. Story-Form Verification Verdict

**Verdict: PASS (ready for Plan Mode consultation once the one F-1 file-creation confirmation and two Step 0 code writes are cleared).**

1. **Preflight & Spec Chain:** `section-1-spec.md` (`1.1`, CONFIRMED v1.10), `part-1-spec.md` (`1.1.1`, CONFIRMED v1.11), and `chapter-003-spec.md` (`1.1.1.003`, CONFIRMED v1.3, full review passed 2026-12-23, `Build mode: whole`) are all in force (`_index.md:94,100,109`). Chapter 002 (`1.1.1.002`) is COMPLETED on disk, closing at `1247.1.3 / PD 3` (`Chapter 002 - The Well at First Light.md:264–310`; `ledger-worlds-calendar/_index.md:66`); no S7→S8 scene continuation.
2. **Scene / Area Structure & Pacing:** Six Area blocks in three scenes (`chapter-003-spec.md:127–136`), no Area files:
   - **S8** (`01–03`, Fast): Ansel Roke (Fast) → Hadric Stoll (Fast) → Elowen Tregear (Fast).
   - **S9** (`04`, Slow): Valia (Slow), with three `* * *` (`⁂` in `.docx`) internal time skips (~1 hr each; lines 467).
   - **S10** (`05–06`, Medium): Valia (Medium) → Ossian Kade (Medium).
   - Overall Chapter pacing: **Medium**. All six Areas carry visible `---` breaks before them (01/04/05 open scenes; 02/03/06 change POV inside a scene; Part 38 Rule 2.4.12) and sequential hidden `<!-- AREA 01 -->`…`<!-- AREA 06 -->` markers in `.md` (excluded from `.docx`).
3. **Word Bands:** Each Area target = **3,000** words; ordinary band **1,650–1,800** (55–60%); all six carry a named `Budget stretch:` up to **2,160** (72% cap, not aim). Chapter `T = 18,000`; ordinary **9,900–10,800**; total allowed **9,900–12,960** (S8: 4,950–5,400 / cap 6,480; S9: 1,650–1,800 / cap 2,160; S10: 3,300–3,600 / cap 4,320). Date lines, `---`/`* * *` marks, and hidden Area markers are excluded from counts (`guardrail-audit-gate-law.md:333–340`).
4. **Calendar Arithmetic & Date Lines (Part 41 R1–R6):**
   - **S8 (Areas 01–03):** `*Year 1246, Ulenor, Nuvil, Day 8*` (`PD -19`, Kind `flashback`). Formula check (Rule 41.3.2.1): `((1246-1247) + 4 + (8-1)) mod 7 + 1 = 10 mod 7 + 1 = 4 = Nuvil`; `((-19+1) mod 7) + 1 = 4 = Nuvil`. Printed once at top of Chapter; no repeat at 02/03.
   - **S9 (Area 04):** `*Year 1247, Ilovany, Nuvil, Day 2*` (`PD 2`, Kind `present`). Formula check: `(0 + 2 + 1) mod 7 + 1 = 4 = Nuvil` (21 days = 3 weeks after PD -19). Printed once after S9 break.
   - **S10 (Areas 05–06):** Same Day 2 (`PD 2`, ~1 hr after Area 04); **no repeated date line**.
   - **R1–R6:** All PASS. R2 step-back from story clock `PD 3` (Ch 002) to `PD 2` at S9 (`cut to another thread`) is informational only; story clock remains `PD 3`. R3 flashback outside nesting allowed (Rule 41.6.1.3). R5 Valia 33, Varys 35. R6 no festival on either day.
5. **Plain Language & Speech:** Governed by `guardrail-plain-language.md` + Part 29 Canon Amendment 2026-12-15. Directness (`22-D`), no-contraction rule (`29.2.1.1c`), double-meaning (`22-9`), unclear figures (`22-11`), and crutch-word counts (`22-7`) bind **narration only**. Speech allows natural fragments, trail-offs, and speaker-habit contractions; fails only on Pattern Rule (Check #4) and blocking plain-language elements (`22-3`, `22-6`, `22-8`, `22-10`).
6. **Planned CDL-2 Emphasis & Whole-Chapter Scoring (Part 35 Area 4.1a):** Scored once as a single Chapter-level CDL-2 block at Gate 2 (`1.1.1.003`), plus Section 1 aggregate row. Planned per-Area emphasis:
   - **01:** COMBAT; NAMED MOVES & TECHNIQUES; LORE & WORLD-BUILDING; EMOTIONS
   - **02:** COMBAT; NAMED MOVES & TECHNIQUES; INFORMATION & INTRIGUE; POLITICAL & FACTION
   - **03:** COMBAT; NAMED MOVES & TECHNIQUES; EMOTIONS; INFORMATION & INTRIGUE
   - **04:** DIALOGUE & SOCIAL INTERACTION; LORE & WORLD-BUILDING; TECHNOLOGY; CHARACTER DEVELOPMENT
   - **05:** DIALOGUE & SOCIAL INTERACTION; TECHNOLOGY; POLITICAL & FACTION
   - **06:** POLITICAL & FACTION; INFORMATION & INTRIGUE; DIALOGUE & SOCIAL INTERACTION; EMOTIONS
7. **Part 29 Visibility, Part 44 Engagement, Part 45 Situation:**
   - **Part 29 Rule 29.12.1.3 (Level-Once):** Header Level Table (`chapter-003-spec.md:54–67`) sets Valia and Varys to **A (Not mentioned)**; all 10 never-shown named characters to **B (Mention once)** at their planned Area; Stoll's sub-level stays open. Every combatant's level is known by/at first blow; bold-italic designations; no stat dumps.
   - **Part 44:** Areas 01–03 each carry a fixed Engagement Ledger (`chapter-003-spec.md:184–200, 277–300, 373–397`); Area 06 report lines read against Area 03's ledger (Rule 44.9.2.1). Gap arithmetic (minor steps, Open/Shut/Barred, anchors) never enters prose (Rule 44.5.3.1–3).
   - **Part 45:** Areas 01–03 each carry a Situation line mapping the 14 readings and move menu (`chapter-003-spec.md:201, 301, 398`).
8. **Named Moves — Manual Ledger CSVs & Generic Register (`ledger-named-moves/_index.md`):**
   - All **14** planned Named Moves verified in Manual Ledger CSVs (exact headers + rows below).
   - **Formatting (Part 2 Rule 3.2.1, Canon Amendment 2026-12-15):** Basic & Intermediate = *italic only*; Advanced & higher = ***bold-italic***. Only ***Axefall Decree*** (`Signature`) is bold-italic; all other 13 moves in Ch 003 are Basic or Intermediate (*italic only*).
   - **`*Level Swipe*` (`MV-BAS-SAB-012-01`) verified:** `moves/basic/SAB.csv:1,68` → `move_type = Basic` (*italic only*), `Attack:Strike`, `INSTANT`, `MINIMAL`, `T1 Unawakened`, description: *"Cut across the front of an approaching person to stop them short without wounding them."* Confirmed non-wounding — does **not** cause the separate thigh wound in Area 03. **ABSENT** from `ledger-named-moves/_index.md` (deferred to first prose Gate 2 per R8 / Part 6 Rule 6.5.5). All other 13 planned moves are present in `ledger-named-moves/_index.md` (L85, L87–L97, L122).
   - **`*Rushing Axeblade*` (`MV-INT-HAL-012-03`) note:** CSV description (`moves/intermediate/HAL.csv:88`) says *"Burst from the hedge..."*; per R8 (`chapter-003-spec.md:918`), keep the move for the forest-edge entry without importing hedge wording or editing the CSV.
9. **Manuscript Handoff & Sequencing:** Step 0 Plan Mode consultation + pre-draft continuity-checker code writes → `Proceed` → Step 1 outline-planner conformance → Step 2 one `area-maker` (staged `.claude/temp/Chapter 003 - The Lone Banner.md`) → Step 3 one `chapter-editor` → Step 4 `chapter_builder.py --mode whole measure` → Step 5 two parallel Gate 1 `continuity-checker` instances (24 checks + 16-J flow) → Step 6 full text + `[CONFIRM WRITE]` → Step 7 `chapter_builder.py --mode whole write` + `check` → Step 8 three parallel Gate 2 lanes (Post-Write Audit, Batched Ledger Update + Spec Sync, CDL-2 Score) → verified-read archive (repo + Bot memory) + `canon-graph/scripts/refresh.py` + changed-files AI pass.

---

## 2. Manual Ledger CSV Verification (Headers + Matched Rows)

| CSV Path (repo-relative) | Blob SHA | Exact Lines | Moves Verified (ID · Name · `move_type` · Prose Form) |
|---|---|---|---|
| `.claude/story-memory/ledger-manuals/moves/basic/SAB.csv` | `7ba8e2809fed` | `1, 68–69` | `MV-BAS-SAB-012-01` *Level Swipe* (`Basic`, non-wounding, **ABSENT** in `ledger-named-moves/_index.md`); `MV-BAS-SAB-012-02` *Angled Counterguard* (`Basic`, `_index.md:97`) |
| `.claude/story-memory/ledger-manuals/moves/intermediate/HAL.csv` | `0ed617273f7c` | `1, 31, 41, 80–81, 84, 88` | `MV-INT-HAL-004-09` *Staticsnatch* (`Intermediate`, `_index.md:93`); `MV-INT-HAL-005-10` *Levering Hookpull* (`Intermediate`, `_index.md:88`); `MV-INT-HAL-011-01` *Brawnhaft* (`Basic`, `_index.md:91`); `MV-INT-HAL-011-02` *Keen Axeblade* (`Basic`, `_index.md:122`); `MV-INT-HAL-011-05` *Rubble Axefall* (`Intermediate`, `_index.md:92`); `MV-INT-HAL-012-03` *Rushing Axeblade* (`Basic`, `_index.md:87`) |
| `.claude/story-memory/ledger-manuals/moves/intermediate/SHD.csv` | `e175b0c02ecf` | `1, 28` | `MV-INT-SHD-004-03` *Unmoving Backbrace* (`Basic`, `_index.md:96`) |
| `.claude/story-memory/ledger-manuals/moves/signature/HAL.csv` | `4b9bf55d3a27` | `1, 137, 143` | `MV-SIG-HAL-013-04` *Subjugating Hookback* (`Intermediate`, `_index.md:94`); `MV-SIG-HAL-013-10` ***Axefall Decree*** (`Signature`, `CAST`, `VARIABLE`, `_index.md:95`) |
| `.claude/story-memory/ledger-manuals/cultivation/moves/basic/BDY.csv` | `c0fae74795d2` | `1–3` | `CMV-BAS-BDY-001-01` *Shoulder Hammer* (`Basic`, `_index.md:89`); `CMV-BAS-BDY-001-02` *Hide Brace* (`Basic`, `_index.md:90`) |
| `.claude/story-memory/ledger-manuals/cultivation/moves/advanced/HEA.csv` | `ba5a11247c20` | `1, 46` | `CMV-ADV-HEA-006-02` *Practised Hand* (`Basic`, `first_area: 1.1.1.001`, `_index.md:85`) |

---

## 3. Compact Source Map & Prior Verified-Read Reuse Candidates

All files below were verified `HEAD == worktree (no-filters) == index` at `bb03af8086fb99f356bdd438ce4e81bb968ca0d9` and read directly in this Step 0 lane.

| Repo-Relative Path | Blob SHA | Lines Read | Coverage / Completion | Prior Reuse Candidate (for Gate 1/2 only) | Key Findings / Rulings |
|---|---|---|---|---|---|
| `.claude/story-memory/phase-section-part-chapter-area-specs/phase-1/section-1/part-1/chapter-003-spec.md` | `8be18bb9b34e` | `1–926` | full / complete | None (always direct) | CONFIRMED v1.3; full review passed 2026-12-23; whole build; R3–R9 settled |
| `.claude/story-memory/phase-section-part-chapter-area-specs/phase-1/section-1/part-1/part-1-spec.md` | `88cda62a6209` | `12–31, 245–259` | routed / complete | Invalidated (SHA changed) | Matches Ch 003 window, threads, back-dated raid outside nesting |
| `.claude/story-memory/phase-section-part-chapter-area-specs/_index.md` | `e37daa5f70f2` | `90–114` | routed / complete | Invalidated (SHA changed) | 1.1, 1.1.1, 1.1.1.003 all CONFIRMED; 001 & 002 COMPLETED |
| `.claude/story-memory/ledger-worlds-calendar/_index.md` | `770a3870ca20` | `58–72` | routed / complete | `ch002-revise.json` (`1–80`, SHA match, eligible) | Story clock `1247.1.3 / PD 3`; Year 1247 Ilovany Day 1 = Orvil |
| `projects/novel-starward-saga/phase-1/section-1/part-1/Chapter 002 - The Well at First Light.md` | `ec5e63e100b6` | `264–310` | routed / complete | `ch002-revise.json` (`1–310`, SHA match, eligible; Gate 1 still reads direct) | Area 05 closes on PD 3 (`Yevil, Day 3`); no S7→S8 continuation |
| `.claude/commands/create-chapter.md` | `e18676c32460` | `38–107, 118–227` | routed / complete | `ch002-create-gate2.json` (`1–464`, SHA match, eligible) | Step 0 DCG + pre-draft code write by continuity-checker (188–203) |
| `.claude/guardrails/audit/guardrail-forced-read-discipline.md` | `fe0d6b1efb6b` | `135–209` | routed / complete | `ch002-create-gate2.json` (`1–217`, SHA match, eligible) | Blob/index/coverage rules; forced full reread on FAIL or Check #21 |
| `.claude/guardrails/_index.md` | `dd9790eb916b` | `1–111` | routed / complete | None | 24 Gate 1 checks; 6 authorized scripts; Tier 0/1 map |
| `.claude/guardrails/audit/guardrail-audit-gate-law.md` | `4ca81a6fb1cf` | `321–415` | routed / complete | `ch002-create-gate2.json` (`1–114, 321–415`, SHA match, eligible) | Whole-Chapter Gate 1/2 rules, word-band check, 16-J flow |
| `.claude/guardrails/commands/guardrail-plan-then-auto-execution.md` | `b06be86a54de` | `1–141` | full / complete | None | Plan Mode → Auto Mode; mandatory build-plan & `[CONFIRM WRITE]` stops |
| `.claude/guardrails/ledger/guardrail-story-spec-law.md` | `155fafec287f` | `1–46` | routed / complete | `ch002-create-gate2.json` (`1–46`, SHA match, eligible) | Spec chain authority; ledger supersedes spec; clean body |
| `.claude/guardrails/tools/guardrail-authorized-scripts-only.md` | `4182eaa79f63` | `1–93` | full / complete | None | Only 6 scripts; `chapter_builder.py --mode whole` for whole builds |
| `.claude/guardrails/quality/guardrail-plain-language.md` | `b44d9e98780d` | `1–407` | full / complete | `ch002-create-gate2.json` (`1–279`, SHA match, partial for full) | Check #22; Directness 22-D & contractions bind narration only |
| `.claude/skills/worlds-calendar-law/SKILL.md` | `3ae378da2f07` | `128–182, 217–306` | routed / complete | `ch001-gate-1-seed.json` (`1–303, 335–461`, SHA match, eligible) | Weekday formula & R1–R6 verified |
| `.claude/skills/narration-novel-creative-flexibility-law/SKILL.md` | `5239d3b57055` | `1402–1473` | routed / complete | `ch001-gate-1-seed.json` (`1069–1712`, SHA match, eligible) | Area 19 DCG; Rule 19.4 No-Asking-What-Canon-Already-Settles |
| `.claude/skills/narration-content-density-law/SKILL.md` | `00280b0efa72` | `191–250, 344–443` | routed / complete | `ch001-gate-1-seed.json` (`1–249`), `ch002-revise.json` (`350–548`), SHA match | Whole-Chapter single CDL-2 block; numbers inform only |
| `.claude/skills/spec-story-specification-law/SKILL.md` | `aad442f7e201` | `185–234` (+ grep) | routed / complete | `ch001-gate-1-seed.json` (`57–687, 748–998`, SHA match, eligible) | Rules 2.4.12, 2.4.13, 9.5.1–9.5.2, whole-build template verified |
| `.claude/skills/narration-dialogue-and-social-interaction-law/SKILL.md` | `fccf3ebc4673` | `677–706` | routed / complete | None checked | Part 29 Rule 29.12.1.3 Level-Once Rule verified |
| `.claude/skills/cultivation-battle-plausibility-law/SKILL.md` | `8c59035b2280` | `185–244` | routed / complete | None checked | Part 44 Area 5 Engagement Ledger & no-arithmetic-in-prose verified |
| `.claude/skills/cultivation-situational-combat-law/SKILL.md` | `8876edb279e5` | `58–92` | routed / complete | None checked | Part 45 Area 2 14-reading Situation Frame verified |
| `.claude/canon-manifest/skill-index.json` | `077a29c05f63` | JSON query (Parts 2,6,28–30,35–36,38–39,41–45) | routed / complete | `ch002-create-gate2.json` (`1–117353`, SHA match, eligible; Gate 1 reads live) | Exact Area ranges confirmed for all routed Parts |
| `.claude/story-memory/ledger-named-moves/_index.md` | `ad0ef933e89b` | `1–96` (+ full scan) | routed / complete | `ch002-create-gate2.json` (`1–173`, `reference_only`) | 13/14 planned moves present; `*Level Swipe*` ABSENT |

*(All 6 Manual Ledger CSVs in Section 2 also verified `HEAD == worktree == index`; no prior eligible JSON cache hits.)*

---

## 4. Separated Decision, Blocker, Gate 1, and Deferral Lists

### Genuine Plan Mode Author Question (1)
- **Pre-draft F-1 file creation for settled caravan crew code (`None`):** R7 (`chapter-003-spec.md:774`) already settles `Code Status: None, by the author's ruling` for the caravan crew (do not reopen R7), but no crew faction file exists in `ledger-people-society-faction/`. Confirm how to record it before drafting:
  1. **(Recommended)** Authorize creating the descriptive faction file `.claude/story-memory/ledger-people-society-faction/caravan-crew.md` (with matching registry pointer) holding only the Area 41.4 B/L block (`**Code Status:** None, by the author's ruling`, `First Area Appearance: Not yet established`, no invented hierarchy/facts).
  2. Direct a different existing ledger destination to hold the settled `None` block, holding drafting until written.

### Mechanical Blockers (Before Launching `area-maker`)
1. **Continuity-checker Step 0 write (`create-chapter.md:188–203`):** Update `.claude/story-memory/ledger-worlds-location/lower-road.md:112–114` to `**Code Status:** None, by the author's ruling` (keeping "No conduct imposed by the road is established").
2. **Continuity-checker Step 0 write:** Record the caravan crew's settled `**Code Status:** None, by the author's ruling` in the author-authorized file (`caravan-crew.md` or alternate destination).

### In-Scope Gate 1 Flags (Carry to Gate 1; Do Not Pre-Settle)
- Scene-touched Check #21 items: Valia's eligible unresolved items 5 and 8 (if touched; do not reopen item 7 EVOLVE); Varys's pending items (if touched in Area 06); Bastion Crowe's unmapped D-2 trigger (*"any real war reaching his order"*); Azure Sky ruling-state code `READINESS` line (*"three generations of nothing"*) in Area 06.
- `*Rushing Axeblade*` (`MV-INT-HAL-012-03`): verify no hedge wording leaks from CSV description into forest-edge prose.
- `*Level Swipe*` (`MV-BAS-SAB-012-01`): verify Basic italic-only marking and non-wounding stop kept separate from the thigh wound.

### Later-Chapter / Post-Prose Deferrals (Out of Scope for Step 0)
- `*Level Swipe*` generic row in `ledger-named-moves/_index.md` + Tregear reciprocal pointer → **Chapter 003 prose Gate 2** (Part 6 Rule 6.5.5).
- Valia's on-page healing of Ansel Roke at Aster House (`***Watchful Restoration***`) → **Chapter 004 Area 01**.
- Varys telling Gale of the raid → **Chapter 005**.
- Brackenhold / border-village reader-only link (through Bison) → **Chapter 006**.
- Narrower fourth width of *First Grip* delivery → **Chapter 004 / 007**.
- Court learning the raiders were Brackenhold's → **post-Novel-Part 1**.

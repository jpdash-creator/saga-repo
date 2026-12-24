---
last_used: 2026-12-23
---
# Gate 1 — 24-Check Continuity Audit Report: Chapter 003 (*The Lone Banner*, `1.1.1.003`)

- **Audited Manuscript:** `/home/ubuntu/attachments/7a008d96-5dd1-4a1d-9501-e34e2e821ebd/chapter-003-edited.md`
  - **Git Blob SHA:** `d4bfdb2efba1f992d2ba7142bbe8e735314fddc1`
  - **Length:** 451 lines | 10,364 builder-eligible words (10,414 raw `wc -w`)
- **Repository Baseline:** `/home/ubuntu/repos/saga-repo`, `main` at `bb03af8` (clean working tree; report-only audit, zero repo edits)
- **Active Spec Chain:** Section Spec `1.1` (CONFIRMED v1.10), Novel-Part Spec `1.1.1` (CONFIRMED v1.11), Chapter Spec `1.1.1.003` (CONFIRMED v1.3, 2026-12-23)
- **Audit Scope:** Whole-Chapter Gate 1, Checks #1–#24 (16-J Flow Review is the separate parallel lane)

---

## Executive Verdict

**VERDICT: PASS (0 FAILs) — BLOCKED ON 2 CHECK #21 AUTHOR QUESTIONS (Gate 2 waits for author rulings on Q21-1 and Q21-2)**

| Severity | Count | Summary |
|---|---:|---|
| **FAIL** | 0 | No blocking prose, continuity, structural, or word-band failures. |
| **CHECK #21 (Author Ruling Required)** | 2 | **Q21-1** Bastion Crowe unmapped D-2 trigger (`bastion-crowe.md` §11.6) at lines 387–435; **Q21-2** Azure Sky Kingdom Collective Behavior Code `THE READINESS` line (`azure-sky-kingdom-state.md:251`) at lines 433–435. |
| **WARN (Operational / Baseline)** | 1 | At `main` `bb03af8`, `.claude/story-memory/ledger-worlds-location/lower-road.md:114` (blob `edd066631a8bd22319be2f2dfd764d0d6f1b1e5e`) still shows the stub (`Not yet registered (stub)... OPEN-AUTHOR`) because Step 0 commit `f81710c` is not on `main`. Per dispatch instruction, the lower-road `None, by the author's ruling` is treated as recorded on the working branch, and the caravan crew's `None, by the author's ruling` is recorded in the Gate 2 session log only (no ledger file or registry row). |
| **INFO** | 5 | Check #8 Level-Once contextual reads (lines 97, 401); Check #11 calendar flashback (line 3) & planned step-back (line 231); Check #17 deferred Gate 2 register write for *Level Swipe* (line 161); Check #5 lawful roman named items inside italic dialogue (lines 319, 337, 351, 439). |

---

## Checks #1–#24 Summary

| # | Check Name | Verdict | Manuscript Lines | Severity | Recommended Disposition |
|---:|---|---|---|---|---|
| 1 | Parts Checked (2–33, 35–45) | PASS | Full (1–451) | — | All 43 Parts routed via `domain-map.json` (see Part Routing below). |
| 2 | Ledgers Checked (all 22 folders) | PASS | Full (1–451) | WARN (baseline) | All active folders routed via `ledger-architecture-map.json`; note `lower-road.md:114` baseline discrepancy on `main` `bb03af8`. |
| 3 | No Em-Dashes | PASS | Full (1–451) | — | 0 em-dashes (`—`) and 0 prose double-hyphens (`--` appears only in HTML comments and `---` breaks). |
| 4 | Contractions & Dialogue Pattern Rule | PASS | Full (1–451) | — | 0 contractions in narration (`one's` at lines 147, 167 are possessives). Speech contractions (`We'll`, `First ring's`, `Board's`, `arm's`, `grip's`, `Bone's`, `I'm`) are lawful. <3 instances of any DF-1–DF-4 fault per Area block. |
| 5 | Dialogue Format `*"..."*` | PASS | 13–443 | INFO | All dialogue uses `*"..."*`. Named items (`*Hourline*`, `*First Grip*`, `*Brightwater Wash*`) at lines 319, 337, 351, 439 lawfully break to roman inside italic speech (Part 28 Rule 20.8.2(c)). |
| 6 | Filter Language (advisory) | PASS | Full (1–451) | — | Minimal filter language; sensory impressions stay direct in deep POV. |
| 7 | Named Moves (CDL2-L6, info only) | PASS | 45–245 | — | 14 Named Moves executed/named across Areas 01–04 (13 new debuts + 1 returning *Practised Hand*). |
| 8 | Cultivation Realm Accuracy & 8-V Level-Once | PASS | 7, 23, 39, 71, 83, 85, 97, 139, 159, 235, 241, 251, 263, 273, 283, 315, 385, 387, 401 | INFO | All 10 Level Table Mentions (`B`) appear once; Valia and Varys (`A`) are unmentioned; Stoll's sub-level is unstated (line 71). Contextual reads: line 97 (*"a low Warrior"*, comparative sensing per §5.0a) and line 401 (*"their leader stood at the very top of that realm"*, required by Area 06 Fight line). |
| 9 | Deep POV Maintained | PASS | Full (1–451) | — | Six single-POV Area blocks (Roke 01, Stoll 02, Tregear 03, Valia 04–05, Kade 06); every POV shift carries a planned `---` break (lines 67, 135, 229, 381). |
| 10 | Word-Band Check (replaces 1,280–2,400) | PASS | Full (1–451) | — | All 6 Areas inside 55%–72% stretch band (1,661–1,831 words); Chapter total 10,364 / 18,000 (57.6%, allowed 9,900–12,960). Exact reconciliation with `measure`. |
| 11 | Part 30 Phase-1 Framework & 11-2 Calendar | PASS | 3, 231 | INFO | No P30-L8 forbidden entities; no P30-L9 sentient monsters (no monsters at all). Date segment 1 (line 3: `*Year 1246, Ulenor, Nuvil, Day 8*`, PD -19, `flashback`) and segment 2 (line 231: `*Year 1247, Ilovany, Nuvil, Day 2*`, PD 2, `present`) satisfy R1–R6; PD 2 step-back from Ch 002's PD 3 is INFO (Rule 41.6.1.2). |
| 12 | Move-Name, Level & Date-Line Marking | PASS | 3, 7–401 | — | All Basic/Intermediate moves italic; Signature ***Axefall Decree*** (line 185) bold-italic; all cultivation levels bold-italic; both date lines exact italic form. |
| 13 | Threshold Consultation | PASS | Full (1–451) | — | No numeric threshold crossed; all Tier D roles remain unnamed per spec R4. |
| 14 | Character Ledger State Verification | PASS | Full (1–451) | — | Matches registered states for Valia, Varys, Isolde Farrow, Bramwell Cog, Tamsin Holt, Yun Ashvale, Ossian Kade, Bastion Crowe, Wulfric Rask, Ansel Roke, Hadric Stoll, Elowen Tregear. |
| 15 | Ledger Obligation Scan | PASS | Full (1–451) | — | Open obligations honoured (Ch 001 finding closed at lines 273–279; Valia's Open Bench at 251–255; *Hourline*/*First Grip*/*Brightwater Wash* introduced; Valia's Great Work and Cog's unfinished device remain sealed). |
| 16 | Novel Thematic Compliance (16-A–16-I, 16-K, 16-DP) | PASS | Full (1–451) | — | Living scenes, no exposition dumps, no Sapphire Line hum/frequency/vibration/resonance/bedrock wording, no Brackenhold author-held card hints, no Court knowledge of Brackenhold. (16-J handled by flow-review lane.) |
| 17 | Entity Naming & 17(b) Manual Ledger `find-name` | PASS | Full (1–451) | INFO | All 14 Named Moves verified via live `manual_ledger_query.py find-name`. *Level Swipe* (`MV-BAS-SAB-012-01`) has `first_area: Not yet established` (deferred Gate 2 write, not a missing record). Zero unauthorized Tier D proper names. |
| 18 | Spec Conformance (per Area & Scene Map) & 18(a) Chain | PASS | Full (1–451) | — | 18(a) chain CONFIRMED (Section 1.1 v1.10, Part 1.1.1 v1.11, Chapter 1.1.1.003 v1.3). All 6 Areas and Scenes S8–S10 conform to core items, anchors, breaks, skips, and settlements (see Plan-vs-Written below). |
| 19 | Prose Vitality (info only) | PASS | Full (1–451) | — | Varied closers across Areas 01–06; clean own-signature voices; no epigram bloat. |
| 20 | Behavioral Conformance (Part 39) | PASS | Full (1–451) | — | All planned Signatures, L29 waiting beats, L36 costs (Valia's unbilled hours across 3 skips; Crowe's cancelled exercise bill at lines 405–407), and collective codes (Azure Sky ruling-state, Nine Halls, Skysworn pair, Redhaft Vanguard) rendered without drift. |
| 21 | Behavioral Change Detection (Part 39 / 43) | **ASK** | 387–435 | **BLOCKING (Ask)** | **2 author questions** (Q21-1 Crowe D-2 trigger; Q21-2 Azure Sky `THE READINESS` code). Prior KEEP/EVOLVE rulings not reopened; Rask kills nobody by his own hand. |
| 22 | Plain Language & 22-D Directness | PASS | Full (1–451) | — | Clean, plain narration; <3 Directness (22-D) findings per Area block; no modern slang; no "low road", "Aster House", "picket", "hedge", "hum", or "sir"/"ma'am". |
| 23 | Battle Plausibility (Part 44) | PASS | 1–225, 401–439 | — | Areas 01–03 match their Engagement Ledgers (no lower side wins a Shut pairing; Rask's Cast cost priced at line 193; no gifted fighter or limit break). Area 06 report matches Area 03 ledger (Rule 44.9.2.1). Areas 04–05: N/A. |
| 24 | Situational Combat Selection (Part 45) | PASS | 1–225 | — | Every move in Areas 01–03 fits its Situation line and terrain/budget (*Level Swipe* at line 161 is non-wounding stop; thigh wound is separate cut at line 163; ***Axefall Decree*** at line 185 uses screened cast + cleared road). Areas 04–06: N/A. |

---

## Check #10 — Word-Band Measurement & Structure Reconciliation

**Official `chapter_builder.py measure` output:**
```text
Area    target   words   ratio  band
01       3,000   1,831   61.0%  55%-72% (stretch)  PASS
02       3,000   1,707   56.9%  55%-72% (stretch)  PASS
03       3,000   1,816   60.5%  55%-72% (stretch)  PASS
04       3,000   1,679   56.0%  55%-72% (stretch)  PASS
05       3,000   1,661   55.4%  55%-72% (stretch)  PASS
06       3,000   1,670   55.7%  55%-72% (stretch)  PASS
Chapter: 10,364 words of T = 18,000 (57.6%); allowed 9,900 to 12,960 words: PASS
result: PASS
```
- **Independent Python count** (whitespace-delimited words excluding `<!-- AREA NN -->`, `---`, `* * *`, and `*Year ...*` date lines): `01: 1831`, `02: 1707`, `03: 1816`, `04: 1679`, `05: 1661`, `06: 1670`, **Total: 10,364** — exact match.
- **Structural markers verified:**
  - `<!-- AREA 01 -->` (1), `<!-- AREA 02 -->` (65), `<!-- AREA 03 -->` (133), `<!-- AREA 04 -->` (227), `<!-- AREA 05 -->` (307), `<!-- AREA 06 -->` (379) — each once, in order, no printed Area titles.
  - Visible `---` breaks at lines 67, 135, 229, 309, 381 (exact match to Scene Map).
  - Date lines at line 3 (`*Year 1246, Ulenor, Nuvil, Day 8*`) and line 231 (`*Year 1247, Ilovany, Nuvil, Day 2*`) — no repeated same-day dates.
  - Internal `* * *` skips in Area 04 at lines 259 (after credit), 281 (after closed finding/record), and 299 (after *Hourline* slips) — exact match to spec :467.

---

## Check #18 — Plan-vs-Written (Per Area Block & Scene Map)

- **Scene S8 (Areas 01–03, Fast, 5,354 words / cap 6,480):**
  - **AREA 01 (lines 1–64, Ansel Roke):** Flashback date + winter anchor (3–5); paired banner (5); Bluecleft shard caravan + Roke's level (7); carters' slip + man in good coat (11–19); narrow beside Skyvein Forest, no village/hedge (21); 8 Senior guards + 6 unawakened (23–25); plain-clothes Warriors emerge (35–39); *Rushing Axeblade* (45), *Levering Hookpull* (47), *Shoulder Hammer* (49), *Hide Brace* (51), *Keen Axeblade* (55); alarm guard's brass horn cliffhanger (61–63). **Conforms.**
  - **AREA 02 (lines 65–132, Hadric Stoll):** Direct continuation mid-horn (69); Stoll `Warrior Level 6` no sub-level (71); route list, wire clamp, man in good coat, *Brawnhaft*/*Rubble Axefall* in motion (73–75); Redhaft Vanguard, Brackenhold, King Osgar Brack, "first of many" (71, 77); Rask `Warrior Level 9 Peak` + *Subjugating Hookback* (83, rear-squad fighter ends guard); *Staticsnatch* + *Levering Hookpull* (93); dull edges (95); chests unchained (101–113); patrol's answering horn + Rask counts eight and orders head held / third wagon taken (117–131). **Conforms.**
  - **AREA 03 (lines 133–226, Elowen Tregear):** Direct continuation on answering horn (137); Tregear `Warrior Level 5 Peak` + 4 pairs (139); soul sense reads Warriors (145); 4-pace gap + *Unmoving Backbrace* & *Angled Counterguard* (151–157); *Level Swipe* non-wounding stop on two lowest (161) + separate thigh cut (163); dry voice redirects to boards (165); Rask's Cast ***Axefall Decree*** tears cultivation half of banner, presses row, kills none, drains reserve (173–193); withdrawal with chests (193–195); 3 dead on road, clerk & Roke gravely hurt, 3 patrol hurt / 0 dead, lone banner mourning, open question (199–225). **Conforms.**
- **Scene S9 (Area 04, Slow, 1,679 words / cap 2,160):**
  - **AREA 04 (lines 227–306, Valia):** Break + Day 2 date line (229–231); Isolde Farrow `Ruler Level 1 Mid` two registers at threshold (235–239); Valia treats yard hand (`Senior Level 3 Mid`) with *Practised Hand* without spectacle (241–249); second yard hand (`Senior Level 5 Low`) credits Queen, Grand Artificer, Iron Dawn; Valia silent + worst-first to carter (251–257); skip 1 (259); Tamsin Holt `Senior Level 4 High`, unused dais, east-ward petitioner heard, Ch 001 finding closed with king's ink + blue wax + record, no full royal style (261–279); skip 2 (281); Bramwell Cog `Ruler Level 2 Low` at rankless bench, collar bevel argued, first clean *Hourline* slips, unguarded grin (283–297); skip 3 (299); four-line note to Aalia sealed in plain wax, text off-page (301–305). **Conforms.**
- **Scene S10 (Areas 05–06, Medium, 3,331 words / cap 4,320):**
  - **AREA 05 (lines 307–378, Valia):** Break, no repeated date, mid-morning sun (309–311); Yun Ashvale `Ruler Level 2 Low` (315); Isolde's delta + held sealed dispatch + "and if it came tomorrow" (319–331); Cog's 90 *First Grip* (3 widths) & 60 *Brightwater Wash* + Isolde asks code question (335–345); Yun's forecasts + 4th width (2 rows narrower, tonight, second cart) + Cog asks code question (349–363); crates leave by yard door, 3 pairs of boots stop at span door (371–377). **Conforms.**
  - **AREA 06 (lines 379–451, Ossian Kade):** Break + POV shift at span door (381–383); Kade `Ruler Level 2 Mid` reads hall as ground (383–385); Crowe `Ruler Level 1 Mid` with wooden counter + Varys level at table (387); Crowe reports 4th death (clerk), Kade's pre-deliberative headcount question (389–395); 3-slot report (Objective, Means, Limits) with confirmed/unconfirmed, clamp found, doubled post (8 pairs), cancelled exercise (401–409); Valia asks after Roke first (417); Court guesses (wire, garble, spy), Crowe says *"None of us knows"* (421–427); Yun warns on unescorted caravans (429); Varys names hinge ("deniable border raid... first blood of the peace"), puts code question to Kade, rules Gale not told yet with reasons first (433–443); Valia leaves silently for kingdom hospital (447–451). **Conforms.**

---

## Check #21 — Author Questions (Blocking Gate 2 Until Ruled)

1. **Q21-1 — Bastion Crowe (Tier B, `bastion-crowe.md` §11.6): Unmapped D-2 Trigger ("any real war reaching his order")**
   - **Source:** `.claude/story-memory/ledger-character-side/bastion-crowe.md` §11.6 & `chapter-003-spec.md:678,783,919`.
   - **Manuscript Evidence (Area 06, lines 387–435):** Crowe's patrol has met a Warrior company it could not beat; four of the caravan are dead; a month of border exercises is cancelled to pay for the doubled post (line 405); Crowe's wooden counter stops turning (line 407); he strips his usual jokes (line 395) and states *"We do not know... None of us knows how they had the road, or whose coats they took off before they stepped out of the trees. Until we have a name, a guess is just a guess."* (line 427).
   - **Question:** Does this deniable border raid trigger Crowe's unmapped D-2 drift ("any real war reaching his order"), or does the author rule `[KEEP PROFILE]` (not yet real war; profile unchanged), `[EVOLVE]`, `[DEFER]`, or `[REVISE CHAPTER]`?

2. **Q21-2 — Azure Sky Kingdom Collective Behavior Code (`azure-sky-kingdom-state.md:251`): `THE READINESS` ("three generations of nothing")**
   - **Source:** `.claude/story-memory/ledger-people-society-faction/azure-sky-kingdom-state.md:251,276` & `chapter-003-spec.md:657,767,783,919`.
   - **Manuscript Evidence (Area 06, lines 433–435):** Varys names the hinge: *"Yet four of our people are dead, and a lone banner came back from the lower road. This is the first blood of the peace."* Followed by: *"Nobody in the room made the old joke about three generations of nothing."*
   - **Question:** With the first blood of the peace drawn, does the author rule `[KEEP PROFILE]` (the code's `THE READINESS` provision and in-group marker stand unchanged while the raid remains deniable and no muster is called), `[EVOLVE]`, or `[DEFER]`?

---

## Part Routing (Parts 2–33, 35–45 via `domain-map.json`)

- **Triggered (21):** Part 2 (Book Structure), Part 3 (Cultivation Realm), Part 5 (Combat Law), Part 6 (Move Taxonomy), Part 8 (Technology Scale), Part 11 (Energy Substance — Bluecleft shard), Part 13 (World Systems & Location), Part 14 (Cosmic Measurement — soul sense), Part 17 (Hero Law), Part 18 (Villain Law — Rask, Stoll, Osgar Brack), Part 19 (Side Character Law), Part 22 (Faction Law), Part 24 (Information & Secrecy), Part 25 (Culture & Social), Part 28 (Creative Flexibility & Naming), Part 29 (Dialogue & Social Interaction), Part 30 (Novel Macro Story Law), Part 36 (Narration Novel Thematic Law), Part 37 (Ledger Schema Law), Part 38 (Story Specification Law), Part 39 (Character Behavioral Synthesis), Part 41 (Calendar & Dating), Part 42 (Manuals & Weapon Style), Part 43 (Character Evolution), Part 44 (Battle Plausibility), Part 45 (Situational Combat Selection). *(26 Triggered)*
- **Not Triggered (14):** Part 4 (Affinity/Heart/Soul rungs), Part 7 (Fusion), Part 9 (Technology Growth), Part 10 (Science Law), Part 12 (Energy Relics/Artifacts), Part 15 (Travel Law), Part 16 (Character Classification), Part 20 (Ideology Law), Part 21 (Civilization Law), Part 23 (Affiliation Law), Part 26 (Psychological Law), Part 27 (Consequence Law), Part 31 (CS%/TS% Synergy), Part 35 (CDL-2 — Gate 2 Area Scorer lane).
- **N/A (3):** Part 32 (Vehicle Law — ordinary horse wagons), Part 33 (Weapon Law — ordinary iron halberds/sabers/spears), Part 40 (Monster Law — no monsters).

---

## Expansions & Source Map

- **Expansions:** `Expansions: none` (only one post-confirmation commit `aa4e452` touched `chapter-003-spec.md:201`, read live in full; zero ledger files changed after `00ff5b1`).
- **Graph Lookups:** `canon-graph/lookup/{names,files,codes,commands,agents,concepts,checks,rules}.tsv` for `chapter_ref 1.1.1.003`, `chapter-003-spec.md`, `lower-road.md`, `Lower Road`, `Ansel Roke`, `Hadric Stoll`, `Elowen Tregear`, `Valia`, `Ossian Kade`, `Varys`, `Yun`, `Bastion Crowe`, `Level Swipe`, `/create-chapter`, `continuity-checker`, `Check 10/12/17/18`, `Part 29 Rule 29.2.1.1`, `Part 42 Rule 42.12.6.1`.
- **Direct Live Reads:**
  - Manuscript `chapter-003-edited.md` (lines 1–451, blob `d4bfdb2efba1f992d2ba7142bbe8e735314fddc1`)
  - `.claude/story-memory/phase-section-part-chapter-area-specs/phase-1/section-1/part-1/chapter-003-spec.md` (lines 1–926)
  - `.claude/story-memory/phase-section-part-chapter-area-specs/phase-1/section-1/part-1/part-1-spec.md` (lines 12–31, 245–259)
  - `.claude/story-memory/phase-section-part-chapter-area-specs/_index.md` (lines 94, 100, 108–109)
  - `projects/novel-starward-saga/phase-1/section-1/part-1/Chapter 002 - The Well at First Light.md` (lines 264–310)
  - `.claude/story-memory/ledger-worlds-calendar/_index.md` (lines 66, 225, 236–238)
  - `.claude/story-memory/ledger-worlds-location/lower-road.md` (lines 105–120, blob `edd066631a8bd22319be2f2dfd764d0d6f1b1e5e`)
  - `.claude/canon-manifest/{domain-map,ledger-architecture-map}.json`
  - `.claude/guardrails/audit/{guardrail-audit-gate-law,guardrail-forced-read-discipline}.md`
  - `.claude/agents/continuity-checker.md` (lines 120–239), `.claude/commands/create-chapter.md` (lines 245–354)
  - `.claude/story-memory/ledger-character-side/bastion-crowe.md`, `ledger-people-society-faction/azure-sky-kingdom-state.md`, `ledger-character-hero/{valia,varys}.md` (Check #21 targeted verification)
  - Live `manual_ledger_query.py find-name` across all 14 Named Moves and all new entities.

---

## Reconciled Handoff Blocks (for Gate 2)

- **CALENDAR:**
  - Segment 1: `*Year 1246, Ulenor, Nuvil, Day 8*` (`1246.12.8 / PD -19`) | Kind: `flashback` | Areas 01–03
  - Segment 2: `*Year 1247, Ilovany, Nuvil, Day 2*` (`1247.1.2 / PD 2`) | Kind: `present` | Areas 04–06 (story clock remains PD 3)
- **NAMED ITEMS:** *Hourline* (Area 04), *First Grip* (Area 05), *Brightwater Wash* (Area 05)
- **NAMED MOVES:** *Rushing Axeblade* (`MV-INT-HAL-012-03`), *Levering Hookpull* (`MV-INT-HAL-005-10`), *Shoulder Hammer* (`CMV-BAS-BDY-001-01`), *Hide Brace* (`CMV-BAS-BDY-001-02`), *Keen Axeblade* (`MV-INT-HAL-011-02`), *Brawnhaft* (`MV-INT-HAL-011-01`), *Rubble Axefall* (`MV-INT-HAL-011-05`), *Subjugating Hookback* (`MV-SIG-HAL-013-04`), *Staticsnatch* (`MV-INT-HAL-004-09`), *Unmoving Backbrace* (`MV-INT-SHD-004-03`), *Angled Counterguard* (`MV-BAS-SAB-012-02`), *Level Swipe* (`MV-BAS-SAB-012-01` — Gate 2 register write), ***Axefall Decree*** (`MV-SIG-HAL-013-10`), *Practised Hand* (`CMV-ADV-HEA-006-02`, returning).
- **MONSTERS:** none.
- **TIER D:** role-only, no new proper names; caravan crew `None, by the author's ruling` to be recorded in the Gate 2 session log only.

---
last_used: 2026-12-23
---
# Chapter 003 Grounding Report — Places & World (`1.1.1.003`, *The Lone Banner*)

- **Mode:** Read-only grounding (Step 0). No repository files edited or committed.
- **Worktree / Base:** `/home/ubuntu/repos/saga-repo`, branch `main` at `bb03af8086fb99f356bdd438ce4e81bb968ca0d9` (clean working tree; all checked files match `HEAD == index == on-disk --no-filters`).
- **Verdict:** **READY FOR PLAN MODE CONSULTATION WITH 1 AUTHOR CONFIRMATION + 2 MECHANICAL STEP 0 WRITES.** Preflight chain is CONFIRMED (`section-1` v1.10, `part-1` v1.11, `chapter-003` v1.3, full review passed 2026-12-23). All four active collective codes and two active location codes are registered/inherited; only the two R7-settled `None` destinations (`lower-road.md` stub replacement and the author-directed F-1 `caravan-crew.md` file) remain as pre-draft mechanical writes before `area-maker` launches.

---

## 1. Canon Graph Lookups & Route Expansions

`Graph lookups:`
- `canon-graph/lookup/names.tsv`: `Lower Road` (5), `Bluecleft Mine` (9), `Bluecleft` (0), `Skyvein Forest` (94), `Signet Court` (138), `Azure Sky Palace` (46), `Redhaft Vanguard` (88), `Azure Sky Military` (1), `Azure Sky Kingdom` (440), `Nine Halls` (289), `Brackenhold` (337), `Iron Dawn` (0), `Hourline` (157), `First Grip` (127), `Brightwater Wash` (81), `Aster House` (111), `Skysworn` (0), `Twinpost` (156), `Lower Ford` (0).
- `canon-graph/lookup/rules.tsv`: `Part 39 Rule 39.23.1.5` (5), `Part 39 Rule 39.23.1.3` (5), `Part 41 Rule 41.6.1.2` (5), `Part 41 Rule 41.6.1.3` (5).
- `canon-graph/lookup/checks.tsv`: `Check 21` (815), `Check 16` (144), `Check 17` (66), `Check 18` (101), `Check 19` (134), `Check 20` (250).
- **Route expansions resolved to exact inclusive ranges:**
  - `ledger-schema-law/SKILL.md`: expanded to `680–754` (Area 2.6 Faction Ledger template, because no `caravan-crew.md` exists).
  - `ledger-named-items/_index.md`: expanded to `1–143` (full; confirms `*Hourline*`, `*First Grip*`, `*Brightwater Wash*` at `128–130` and `*Skyveil*` at `125`).
  - `redhaft-vanguard.md`: expanded to `1–110` (full; links Areas 01–03 leadership, levels, and code).
  - **Unverified / unrouted paths:** `azure-sky-military.md:172–218, 523–562, 624–672` and `azure-sky-kingdom-state.md:333+` were not needed for Places & World code/fact decisions (office address is settled in `chapter-003-spec.md:864`; MA.3–MA.6 are summarized in `azure-sky-military.md:833`). No monster ledger files were routed (`chapter-003-spec.md:8,106` confirms no monster is planned).

---

## 2. Compact Source Map & Verified-Read Reuse Candidates

All Step 0 decisions below rest on **direct current-source reads** at `bb03af8`. Prior tracked JSONs in `.claude/story-memory/verified-reads/{ch001,ch002}/` (and Bot memory copies) were checked for future Gate 1/Gate 2 reuse eligibility (`HEAD == index == worktree` and `completion == complete` and `status == eligible`).

| Repo-relative path | Blob SHA (`HEAD=idx=disk`) | Lines read | Coverage | Comp. | Provenance / Future Gate 1–2 Reuse Candidate | Key findings / rulings |
|---|---|---|---|---|---|---|
| `.claude/story-memory/phase-section-part-chapter-area-specs/phase-1/section-1/part-1/chapter-003-spec.md` | `8be18bb9b34ebb434fa4bbaea79d5ec6728fee5b` | 1–926 | full | complete | Direct (always direct at gates) | CONFIRMED v1.3 (2026-12-23), full review passed; R7 settles Lower Road & Caravan Crew = `None`; S8–S10, 6 Areas, 3,000 target / 2,160 cap. |
| `.claude/story-memory/phase-section-part-chapter-area-specs/phase-1/section-1/part-1/part-1-spec.md` | `88cda62a620934fb37509d996e41926dd097407f` | 12–31, 246–255 | routed | complete | Direct (prior JSON SHA `b78fdf9efea7` stale) | Window PD 1–92; C3 flashback outside nesting (Rule 41.6.1.3); raid is pre-Phase backstory. |
| `.claude/story-memory/phase-section-part-chapter-area-specs/_index.md` | `e37daa5f70f27c908c32aa7e4c4bce01c209ac28` | 90–114 | routed | complete | Direct (prior JSON SHAs stale) | `section-1` CONFIRMED v1.10; `part-1` CONFIRMED v1.11; `chapter-003` CONFIRMED v1.3 (0/6 Areas). |
| `.claude/story-memory/ledger-worlds-calendar/_index.md` | `770a3870ca20e35f5e6e34bfc6ba62c3e693f6dc` | 58–72 | routed | complete | Direct; **eligible** in `ch002-revise.json` (`1–80`) | Clock: `Year 1247, Ilovany, Yevil, Day 3` (`1247.1.3 / PD 3`); weekday of Ilovany Day 1 = `Orvil`. |
| `projects/novel-starward-saga/phase-1/section-1/part-1/Chapter 002 - The Well at First Light.md` | `ec5e63e100b6d95005dce70bb215b3b778172c34` | 264–310 | routed | complete | Direct; **eligible** in `ch002-revise.json` (`1–310`, full) | Area 05 opens `*Year 1247, Ilovany, Yevil, Day 3*`; no S7→S8 continuation. |
| `.claude/commands/create-chapter.md` | `e18676c3246097e168aad8c2f663072746988562` | 38–107, 118–227 | routed | complete | Direct; **eligible** in `ch002-create-gate2.json` (`1–464`, full) | Lines 187–205: continuity-checker writes confirmed Step 0 codes before `area-maker`; F-1 route for formation with no file. |
| `.claude/guardrails/audit/guardrail-forced-read-discipline.md` | `fe0d6b1efb6bab0a7698729110a15d5de11aaa38` | 135–209 | routed | complete | Direct; **eligible** in `ch002-create-gate2.json` & `ch002-revise.json` (`1–217`, full) | Exact path + HEAD/index/disk SHA + inclusive range required; whole-source reread on possible FAIL or Check #21. |
| `.claude/story-memory/ledger-worlds-location/lower-road.md` | `edd066631a8bd22319be2f2dfd764d0d6f1b1e5e` | 1–114 | full | complete | Direct (no prior JSON) | **Blocker:** lines 112–114 still `Not yet registered (stub)` / `OPEN-AUTHOR`; must be updated to `None, by the author's ruling`. |
| `.claude/story-memory/ledger-worlds-location/bluecleft-mine.md` | `ddf06c03ffc018235cb56f8b9a90852849baa876` | 1–89 | full | complete | Direct (no prior JSON) | Stub code (87–89), but no C3 scene occurs at the mine (named once in thought, Area 01). |
| `.claude/story-memory/ledger-worlds-location/skyvein-forest.md` | `e1af198373666fefc1aa9365cb33fdc89bbdaa90` | 1–197 | full | complete | Direct; partial `eligible` in `ch002-create-gate2.json` (`3–10,66–69,110–116`) | Code Status: `None, by the author's ruling of 2026-10-19` (197). §5.14 holds road-side *Skyveil* screen & dulled soul sense. |
| `.claude/story-memory/ledger-worlds-location/signet-court.md` | `0d5dae5d275cded1eb6ef0a6775b862b4aefc2de` | 1–113 | full | complete | Direct (no prior JSON) | Code Status: `Registered 2026-10-06` inherited from `azure-sky-palace.md`, pointed 2026-10-08 (113). §5.2–5.3 hold hall details. |
| `.claude/story-memory/ledger-worlds-location/azure-sky-palace.md` | `a869b77156cbc38f9dcc15e1c904f4c0b10ccd48` | 100–206 | routed | complete | Direct (prior JSON invalidated) | Location-form code `Registered 2026-10-06` (193–206); covers whole palace complex incl. Signet Court & Twin Courts Bridge. |
| `.claude/story-memory/ledger-people-society-faction/redhaft-vanguard.md` | `a69383590dbbf6a9e01ffe92c633fb437dd98ea8` | 1–110 | full | complete | Direct (no prior JSON) | Code `Registered 2026-10-08`; `NO MARK` amended 2026-10-22 (hidden red band under plain clothes); `NO SOLDIER'S BLOOD` removed 2026-10-18. |
| `.claude/story-memory/ledger-people-society-faction/azure-sky-military.md` | `7404f18990a9742629557b65df1751e5e5a18b84` | 805–854 | routed | complete | Direct (no prior JSON) | Skysworn patrol code `Registered 2026-10-08`, amended 2026-10-17 (`THE PAIR IS THE SMALLEST BODY`); horn/arrival/casualty drills `OPEN-AREA`. |
| `.claude/story-memory/ledger-people-society-faction/azure-sky-kingdom-state.md` | `8670cf7fe38694c5bd664bdc9ad20338677cd0d1` | 240–293 | routed | complete | Direct (prior JSON `reference_only`) | Ruling-state code Registered (5 locked elements incl. `THE FORMS ARE KEPT`; rank-blind `"and if it came tomorrow"`). |
| `.claude/story-memory/ledger-people-society-faction/nine-halls.md` | `9fa1e0385b1aece82c9cef0e1857f6fdcb87481b` | 238–297 | routed | complete | Direct (no prior JSON) | Code Registered, amended 2026-10-17: `NOBODY IS FORCED ACROSS` only (`SHOWN, NOT TOLD` dropped); binds Yun Ashvale. |
| `.claude/story-memory/ledger-people-society-faction/_index.md` | `2b0b2c853bed7ec22789f028b71d982295290640` | 1–103 | full | complete | Direct (prior JSON `reference_only`) | 12 entries total. **Confirmed:** no `caravan-crew.md` and no separate `iron-dawn.md`. |
| `.claude/story-memory/ledger-worlds-kingdom-state/brackenhold.md` | `1dd3ae063215a8e4c972c7465dbfde92639212c2` | 1–116 | full | complete | Direct (no prior JSON) | North-west across lower ford (2026-10-18); meets Azure Sky & Gale at Greenhollow Cross, not Ember Reach (2026-12-15); Court does not know origin. |
| `.claude/story-memory/ledger-named-items/_index.md` | `369bc5a849bdd2ccb443d9b986d5aaa7cb72a0ba` | 1–143 | full | complete | Direct; partial `eligible` in `ch002-create-gate2.json` (`123–129`) | `*Hourline*` (128), `*First Grip*` (129), `*Brightwater Wash*` (130) all `Active`, `Not yet established`, italic without article. |
| `.claude/skills/ledger-schema-law/SKILL.md` | `e7fec3522f00091645f4294493e9f0c61210355f` | 62–81, 680–754 | routed | complete | Direct; **eligible** in `ch001-gate-1-seed.json` (`20–2315`) | Threshold F-1 (68–72) allows author-directed pre-draft faction file on Area 2.6 template (680–754) with `First Area Appearance: Not yet established`. |
| `.claude/skills/character-behavioral-synthesis-law/SKILL.md` | `9b68a2c20a863d19185f9e8f1aa8546f1ebe5c7b` | 3205–3224, 5980–6014 | routed | complete | Direct; **eligible** in `ch001-gate-1-seed.json` (`3061–3650`, `5690–6241`) | Rule 39.23.1.5 (3217): unregistered collective/location blocks drafting; Area 41.4 code block schema (5982–6012). |

---

## 3. Collectives, Locations & Code Status Inventory (Part 39 Rule 39.23.1.5)

### Collectives appearing together
1. **The Redhaft Vanguard** (Areas 01–03) — **Registered** (`redhaft-vanguard.md:83–110`, 2026-10-08; `NO MARK` amended 2026-10-22; `NO SOLDIER'S BLOOD` removed 2026-10-18). Narration-only name; no character says it in C3.
2. **Skysworn patrol / picked border-post picket** (Area 03) — **Registered** (`azure-sky-military.md:818–847`, 2026-10-08; amended 2026-10-17 for Captain Tregear + 8 Warriors in 4 pairs; `THE PAIR IS THE SMALLEST BODY`).
3. **Azure Sky Kingdom — Ruling State** (Areas 04–06) — **Registered** (`azure-sky-kingdom-state.md:240–293`; 5 author-locked elements incl. `THE FORMS ARE KEPT` and rank-blind `"and if it came tomorrow"`). Binds Valia, Varys, Cog, Isolde, Tamsin Holt, Kade, Crowe.
4. **The Nine Halls** (Areas 05–06) — **Registered** (`nine-halls.md:238–297`; amended 2026-10-17: `NOBODY IS FORCED ACROSS` only; `SHOWN, NOT TOLD` dropped). Binds Yun Ashvale; group-scene test runs per code, not per room.
5. **Bluecleft caravan crew** (mine guards, carters, clerk; Areas 01–03) — **Settled `None` (R7, `chapter-003-spec.md:774`), awaiting pre-draft recording.** Confirmed **no dedicated file** in `ledger-people-society-faction/_index.md`. Recording requires an author-directed Threshold F-1 file (Part 37 Area 2.6 template, proposed descriptive path `.claude/story-memory/ledger-people-society-faction/caravan-crew.md`, NOT a proper name or new faction claim, `First Area Appearance: Not yet established`, Area 41.4 B/L block with `**Code Status:** None, by the author's ruling`) plus an `_index.md` pointer row.
6. **Iron Dawn** (Area 04) — **Not appearing together** (named once in passing by a yard hand crediting the makers). Lives inside `azure-sky-kingdom-state.md`; no separate file in `ledger-people-society-faction/_index.md`.

### Locations with 2+ named actors
1. **The Lower Road** (Areas 01–03) — **Settled `None` (R7, `chapter-003-spec.md:774`), awaiting pre-draft recording.** `lower-road.md:112–114` still reads `Not yet registered (stub)` and stale `OPEN-AUTHOR`. Must be updated to `**Code Status:** None, by the author's ruling` (keeping `"No conduct imposed by the road is established."`) before drafting.
2. **Skyvein Forest** (Areas 01–03, road-side edge only) — **Registered `None`** (`skyvein-forest.md:197`, author ruling 2026-10-19).
3. **The Signet Court** (Areas 04–06) — **Inherited by pointer** (`signet-court.md:113` → `azure-sky-palace.md:193–206`, `Registered 2026-10-06`, pointed 2026-10-08).
4. **Bluecleft Mine** — Stub `Not yet registered` (`bluecleft-mine.md:89`), but **no scene occurs there** (named once in Roke's thought in Area 01); not a C3 blocker.

### Monsters
- **None routed.** No monster appears or is alluded to in any Area (`chapter-003-spec.md:8,106,245,339,436`); wagon teams are ordinary animals; P30-L9 clean.

---

## 4. Key World & Continuity Verifications

- **Alarm guard / patrol relationship:** The alarm guard's horn in Area 01 brings Captain Tregear's patrol (whose pair-one senior hand blows the answering horn in Area 02/03); Roke's separate defence orders are to hold the head wagon and get carters under the wagons (`chapter-003-spec.md:224,920`). Patrol horn and response drills remain `OPEN-AREA` in `azure-sky-military.md:829–831` (small fact logged, not a code provision).
- **Knowledge boundaries (Roke vs. Stoll vs. Court):**
  - *Roke (Area 01):* reads the toll-house carters' slip, glimpses the unnamed man in a good coat walking away, senses an unmarked Warrior company; knows nothing of the leak, clamp, Brackenhold, or Vanguard.
  - *Stoll (Area 02):* knows the copied route list, the wire clamp at the relay hut (reading toll-house notices), the unnamed man, the Redhaft Vanguard, Brackenhold, and King Osgar Brack (3 years crowned); does **not** know the author-held card (only Osgar Brack knows it).
  - *Signet Court (Area 06):* **Confirmed** = raid date/place, 4 dead (2 guards, 2 caravan folk; 4th died in the night), Roke alive/gravely wounded in the kingdom hospital, patrol hurt (0 dead), 2 head chests lost, ~20 plain-clothes Warriors with halberds, lone banner, and **the clamp Kade's hands found on the wire at the relay hut by the lower ford + the post's first dispatch lost to it** (explaining the 3-week delay). **Unconfirmed / Unknown** = raiders' identity/kingdom (Brackenhold, Vanguard, Rask, Osgar Brack stay unknown; Court learning Brackenhold is deferred past Novel-Part 1) and how they knew the road (clamp's role in the route leak, who laid it, how long it hung, route slip, unnamed man, clerk's garble remain guesses). The wire clamp is **lapsed** (2026-10-31 ruling): no later payoff is owed.
- **Named items (`ledger-named-items/_index.md:128–130`):**
  - *Hourline* (Area 04): plain wire, relay posts, clean first slips; **zero** Sapphire Line hum/frequency/vibration/resonance/bedrock wording.
  - *First Grip* (Area 05): 90 cord-and-leather sleeves in 3 widths; narrower 4th width decided for cutting that night, not in these crates.
  - *Brightwater Wash* (Area 05): 60 bottles, poured fresh each night.
  - All three are italic without leading article (`the *Hourline*`) and `First Area Appearance: Not yet established` until Gate 2.
- **C4 treatment boundary:** Area 06 shows Valia leaving for "the kingdom hospital" with **no healing and no healing-move name** (`chapter-003-spec.md:43,617,811,894`). Do not name Aster House in C3; on-page treatment at Aster House belongs to Chapter 004 Area 01 (Day 2 afternoon).
- **Variant place names:** Use `"the lower road"` (below the lower ford, Bluecleft road) — **never** `"the low road"` (miller's road in C1 Area 04) and not Ashford (`chapter-003-spec.md:778`, `lower-road.md:16`). Use `"the kingdom hospital"` (descriptor, not Aster House). Use `"patrol"` in prose/speech (`"picket"` is plan/ledger only; `chapter-003-spec.md:860`).

---

## 5. Separated Action Items

### A. Genuine Plan Mode Author Question (1)
- **F-1 destination for the settled R7 Caravan Crew `None` code:** R7 already settles `Caravan crew collective code: None, by the author's ruling` (do **not** reopen R7). Because no dedicated crew file exists in `ledger-people-society-faction/_index.md`, confirm the Part 37 Threshold F-1 destination before the continuity-checker writes it:
  1. **Authorize descriptive pre-draft file `ledger-people-society-faction/caravan-crew.md` + `_index.md` pointer (Recommended)** — uses Part 37 Area 2.6 template with `First Area Appearance: Not yet established` and Area 41.4 `**Code Status:** None, by the author's ruling`; establishes no proper name, hierarchy, or new faction claim.
  2. **Record the settled `None` status on an existing file instead** (e.g., a note in `bluecleft-mine.md`) rather than creating a new faction file.
  3. **Hold drafting** until you direct a different destination.

### B. Mechanical Pre-Draft Blockers (2 — Continuity-Checker Step 0 writes, before `area-maker`)
1. Update `.claude/story-memory/ledger-worlds-location/lower-road.md:112–114` to replace the stub/`OPEN-AUTHOR` text with `**Code Status:** None, by the author's ruling` (keeping `"No conduct imposed by the road is established."`).
2. Write the confirmed F-1 caravan-crew record with `**Code Status:** None, by the author's ruling` (per Author Question A above).

### C. In-Scope Gate 1 Flags (preserve; not Plan Mode questions)
- Check #21 enquiries where touched: Valia items 5/8; Crowe's unmapped D-2 trigger (`"any real war reaching his order"`); ruling-state `READINESS` (`"three generations of nothing"`); `[DERIVED]` code fields on `redhaft-vanguard.md`, `azure-sky-military.md`, `azure-sky-kingdom-state.md`, and `azure-sky-palace.md`.
- Open address-form slots if reached in drafting (office address in court is settled; do not coin open forms).
- `*Level Swipe*` register row enters `ledger-named-moves` at Gate 2 only.

### D. Later-Chapter Deferrals (do not reopen)
- Court learning the raiders were Brackenhold's (deferred past Novel-Part 1).
- How/whether Gale's telling appears on the page (Chapter 005).
- Roke's on-page healing at Aster House with ***Watchful Restoration*** (Chapter 004 Area 01).
- Reader-only link between Brackenhold and the border village's hostile neighbour (Chapter 006).
- Author-held Brackenhold card (sealed; only King Osgar Brack knows it).
- Wire clamp later payoff (lapsed by 2026-10-31 ruling).

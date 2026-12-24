---
last_used: 2026-12-23
---
# Step 0 Outline-Planner Verification — Chapter 1.1.1.002 (*The Well at First Light*)

**Repo / Commit:** `jpdash-creator/saga-repo` @ `main` `6a5b675` (read-only; no repo files modified)  
**Graph lookups:** `parts.tsv` (`Part 38`, `Part 41`), `files.tsv` (`chapter-002`, `part-1`, `calendar`, `outline-planner`, `create-chapter`, `Chapter 001`, `minotaur.md`), `names.tsv` (`Lowen`, `Hercules`, `Neot`, `Bison`, `Cador`, `Jowan`, `Enyd`, `Newlyn`, `Thornweft`), `codes.tsv` (`1.1.1.002`)

---

## 1. `/create-chapter` Preconditions (`.claude/commands/create-chapter.md:57-95`)

| # | Precondition | Status | Citation / Finding |
|---|---|---|---|
| 1 | Spec chain in force | **PASS** | `phase-section-part-chapter-area-specs/_index.md:94,100,108`: Section `1.1` `CONFIRMED` (v1.10), Novel-Part `1.1.1` `CONFIRMED` (v1.11), Chapter `1.1.1.002` `CONFIRMED` (v1.2, 2026-12-23). |
| 2 | Whole-build spec completeness & review | **PASS** | `chapter-002-spec.md:37-39,106-115,129-131,205-207,279-281,351-353,426-428,740`: `Build mode: whole`, `Chapter pacing: Medium`, `Chapter size target: 15,000`, all 5 Areas carry pacing, `3,000` target, and `0.72` stretch + reason; Scene Map S4–S7 complete. Line 740 carries `"Full review passed, author says ready for /create-chapter (2026-12-23)"` — no review warning owed. |
| 3 | No Area files / not already built whole | **PASS** | `projects/novel-starward-saga/phase-1/section-1/part-1/` contains only `Chapter 001 - The Capital Waking.md/.docx`; no `chapter-002/` dir, no `Chapter 002` files, all 5 Area rows `PLANNED`. |
| 4 | Dependency preflight (`chapter_builder.py check --deps`) | **WARN** | `python-docx is NOT installed` (exit 1) on this VM. Run `pip install -r .claude/tools/requirements.txt` (or `pip install "python-docx>=1.1.0"`) in the writing session before invoking `chapter_builder.py`. |
| 5 | Previous text & calendar Current Position | **PASS** | `Chapter 001 - The Capital Waking.md` (260 lines) on disk; ends at the Sword Court hours after sunrise on Day 1 (*"Ruan Fenner had not picked up a sword since."*). `ledger-worlds-calendar/_index.md:66`: Story clock `Year 1247, Ilovany, Orvil, Day 1`, Last written Area `1.1.1.001` (`1247.1.1 / PD 1`), Weekday of Ilovany Day 1 `Orvil`. |

---

## 2. Provisional Build Plan Verification

| Plan Item | Status | Spec / Canon Citations |
|---|---|---|
| **S4 / Areas 01–02:** Year 1247 Ilovany Orvil Day 1; opening date only, no break between 01 and 02; Slow→Medium; same-first-light cut from Ch001; Lowen's request takes Hercules from well to crossing; cask pays off; cover holds; bridge look unanswered. | **PASS** | `chapter-002-spec.md:24,38,112,122-123,129,132-133,141-143,162,205,208,218,229,238,608,641-643,647,676,735,737`; `part-1-spec.md:49-63`. Step back inside Day 1 is a planned cut to another thread (Part 41 Rule 41.6.1.2; date unchanged). Hidden `<!-- AREA 02 -->` marker only between 01 and 02. Bridge look resolution explicitly deferred by author (2026-12-23, line 735); Ch008 thematic echo only. |
| **S5 / Area 03:** Nuvil Day 2; break + date line; Medium; lashing; Neot spots jam, Bison diagnoses/mends, Cador explains crane, Neot credited; loaded cart leaves. | **PASS** | `chapter-002-spec.md:24,38,113,272,279,282,291-292,312,323,641,646,676,687-688,732`. Neot Hosken stays Tier D & silent for this authorized discovery-and-credit beat (line 732). |
| **S6 / Area 04:** Nuvil Day 2; break, no repeated date; Medium; cart stopped, child safe; Jowan blames Neot; Enyd names the hall; one flat question; Newlyn clears Neot; lane turns to axle. | **PASS** | `chapter-002-spec.md:24,38,69,114,344-345,351,354,363-364,384-385,395,641,676,689,700,733-734`. Jowan blames Neot by name to the lane (not to his face); Enyd names the hall only (no summons/referral; Senior Level 1 Low sensed once); Newlyn Pengelly stays Tier D for this one finding (line 733). |
| **S7 / Area 05:** Yevil Day 3; break + date line; Slow; sowing, forest edge from the field; plank, red posts, *Thornweft* curtain; end on the forest without entering it. | **PASS** | `chapter-002-spec.md:24,38,71-72,115,419,426,429,438-439,449,459-461,592,625,641,676,728`. *Thornweft* counts as 1 of up to 3 trees from author's 15 (never *Eldergrain*, *Mistcrown*, *Deepdrinker*, or *Sapphire Larch*); posts' meaning and plank's owner unstated (line 728); neither man senses or enters the forest (line 625). |
| **Word Budgets:** Each Area 3,000 target, 1,650–1,800 standard (55%–60%), stretch 2,160 (72%); Chapter band 8,250–10,800. | **PASS** | `chapter-002-spec.md:39,112-115,130-131,206-207,280-281,352-353,427-428,715`; `create-chapter.md:108-112`. S4 budget 6,000 (cap 4,320); S5–S7 each 3,000 (cap 2,160); T = 15,000; 0.55 T = 8,250, 0.72 T = 10,800. Draft aims a little under 2,160 per Area (over 2,160 blocks at Gate 1). |

---

## 3. Live Open / Deferred / New Branches Requiring Author Input

**None (0 blocking branches).** All prior Open/Deferred items in `chapter-002-spec.md` Section 7 are settled or explicitly deferred beyond Chapter 002:
- Tier D names (4 standing + 9 settled at Step 0): settled (`lines 651, 687`).
- Address forms: settled 2026-12-23 — drop "Carter"/"Miller" calls; bare first names or unstated (`line 736`).
- Level Table & first readings: settled 2026-12-23 (`lines 54-72, 727, 734`).
- Area 05 plank, three red posts, *Thornweft* curtain: settled 2026-12-23 (`line 728`).
- Neot Hosken & Newlyn Pengelly Tier D scope: settled 2026-12-23 (`lines 732-733`).
- Area 02 bridge look: explicitly deferred by author on 2026-12-23 (`line 735`; do not reopen).
- Carried Check #21 flags & Bison's question habit: explicitly `[DEFER]` (`lines 692, 701`; Gate 1 info only).
- Aegon position registry row & Bison's first named move: historical/closed (`lines 598-599, 690`).
- Unset world details (distance, market weekday, shrine's god, hall procedure, two towns): settled as unset (`line 571`).

---

## 4. Pre-Draft Ledger Writes & Collective/Location Codes (Part 39 Rule 39.23.1.5)

**None owed (0 pre-draft ledger writes, 0 blocking code questions):**
- `ledger-worlds-location/greenhollow-cross.md:285` — `Code Status: None, by the author's ruling of 2026-10-06`. Covers pointer rows (Hedge Well, Alder Bridge, Rowantree Inn, Longsaw Mill) and `ledger-worlds-travel/alder-bridge.md` (which points to `greenhollow-cross.md`).
- `ledger-worlds-location/skyvein-forest.md:196` — `Code Status: None, by the author's ruling of 2026-10-19`.
- `ledger-people-society-civilization/minotaur.md:162` — `Code Status: Registered, date OPEN-AUTHOR` (binds Bison inwardly/invisibly).
- `ledger-people-society-faction/azure-sky-kingdom-state.md:244` — `Code Status: Registered, date OPEN-AUTHOR` (does not bind Hercules or the village).

---

## 5. Verdict

The provisional build plan is **ready for Step 0 build-plan confirmation** (`Proceed` → Auto Mode), with one environment note: install `python-docx` before running `chapter_builder.py` (Precondition 4).

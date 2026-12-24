---
last_used: 2026-12-23
---
# Gate 1 Flow & Neighbour Review — Check #16 Dimension 16-J
**Chapter:** `1.1.1.002` — *Chapter 002: The Well at First Light* (combined revision, `/revise-chapter` Step 2)
**Repository / Branch / HEAD:** `jpdash-creator/saga-repo` · `devin/1798009718-chapter-002` · `a4f7b470b39679ae32daca9c0f03d34900ebf3c7`
**Staged Input Blob:** `ec5e63e100b6d95005dce70bb215b3b778172c34` (`Chapter 002 - The Well at First Light - revision.md`)
**Diff vs. HEAD:** 3 lines changed — Area 01 (S4) lines 72 and 80; Area 04 (S6) line 230. No edits made to repo or staging.

---

## 1. Verdict

**Check #16 Dimension 16-J (Flow & Neighbour Review): PASS**

- **Blocking findings (16-J Read 1):** 0
- **Author questions / escalations:** None
- **Required fixes:** None

---

## 2. Neighbour Check & Seam Table

| Edge / Seam | Type & Planned Spec Rule | Visible Break / Date Line | Carry-Over Verification | Result |
|---|---|---|---|---|
| **Ch 001 → Ch 002 (Area 01, S4)** | Incoming same-dawn cut (`1.1.1.001` → `1.1.1.002`, PD 1 → PD 1; Part 41 Rule 41.6.1.2) | Chapter header + `*Year 1247, Ilovany, Orvil, Day 1*` (line 12) | Ch 001 closes in the Sword Court after the morning bells (line 260). Ch 002 steps back inside Day 1 to first light at the Hedge Well in Greenhollow Cross (white light without gold, frost, new thread). Planned cut; no unplanned break. | **PASS** |
| **Area 01 → Area 02 (S4 unbroken)** | Same scene, same POV (Hercules), unbroken join | No `---`, no repeated date line (lines 82–86) | Area 01 ends with Hercules having hooked both buckets onto the yoke, taking the first step down the path with the question unsaid, and Bison stepping off onto the open ground as light reaches the foot of the trees (lines 80–82). Area 02 opens in motion on the slope with the yoke shifting and Bison angling down the open ground (line 86). No second opening, no recap, no gap. | **PASS** |
| **Area 02 → Area 03 (S4 → S5)** | Planned time jump (one night, PD 1 → PD 2), same POV (Hercules) | `---` (line 148) + `*Year 1247, Ilovany, Nuvil, Day 2*` (line 150) | Anchored immediately by yesterday's frost vs. the night's frost gone from the mill yard stones (line 152). | **PASS** |
| **Area 03 → Area 04 (S5 → S6)** | Planned *in medias res* cut (same Day 2, ~1 hour later), same POV (Hercules) | `---` (line 206), no date line (same Day 2; Rule 2.4.12) | Area 03 ends with the loaded low cart (eight sacks, Neot beside it, Jowan's rope) going down the lane (line 202). Area 04 opens inside the slide on the rut (line 208). | **PASS** |
| **Area 04 → Area 05 (S6 → S7)** | Planned time jump (one night, PD 2 → PD 3), same POV (Hercules) | `---` (line 266) + `*Year 1247, Ilovany, Yevil, Day 3*` (line 268) | Anchored by the lame cart propped up in Newlyn's yard with its wheel against the wall and seed going out by hand (lines 270–272). | **PASS** |
| **Ch 002 → Ch 003** | Outgoing edge | N/A | Chapter 003 is unwritten (no file on disk). | **N/A** |

---

## 3. Targeted Revision Traces

### 3.1 Both Buckets & Bison's Movement (Area 01 → Area 02, lines 64, 70, 72, 80, 86, 90, 102–114)
- **Line 64:** Hercules tells Lowen *"There are two full here."* Both full buckets are on the paving by the yoke.
- **Line 70:** Bison lifts the loose strap clear of Hercules's sleeve and takes the bucket farthest from the path, stepping past Lowen.
- **Line 72 (revised):** *"Hercules hooked the remaining bucket onto the yoke and steadied it on the stones."* — Correctly accounts for only one bucket remaining at the yoke while Bison holds the other.
- **Line 80 (revised):** *"Lowen started down ahead of him to free the bakery door. Bison brought the other bucket back. Hercules hooked it on, took the yoke on his shoulders and came a little forward until the two buckets hung evenly."* — Cleanly restores the second bucket to the yoke before Hercules lifts.
- **Line 82 (Bison's movement):** Bison is on the other side of the well with his face to the moving air, then comes off the paving onto the open ground beside the path as the light reaches the foot of the trees. Returning the bucket at line 80 does not disturb his subsequent movement into Area 02 (line 86).
- **Lines 86, 90, 102–114 (Area 02):** Hercules carries both buckets down the slope (86); Pasco remarks on *"both buckets"* (90); Hercules pours the first into the bakery tub (102), sets the empty down (106), sets the second bucket inside (110), and leaves the yoke against the wall (114). Full continuity. **PASS**.

### 3.2 Hercules's Position Relative to the Cart (Area 04, lines 222–234)
- **Line 222:** Bison wedges the wheel; Hercules's shoulder comes clear of the bed, and he keeps his hands on it only until sure it will not come after him.
- **Line 224:** Hercules leaves the cart, goes to Ebrel on the verge, lifts her from the grass, and hands her to the woman.
- **Line 230 (revised):** *"Hercules's fingers took a moment to straighten."* — Removes the pre-revision repeated release (*"Hercules took his hands from the cart. The load was not on them anymore, but..."*), eliminating the spatial contradiction with line 224.
- **Lines 232–234:** Hercules watches Ebrel take a step without limping, then *"He could turn back to the cart then."* Enyd Carrow sets her basket beside Ebrel. No repeated release; position is coherent throughout. **PASS**.

---

## 4. Old-Text Facts Cited by Later Areas or Chapters

- **Later Chapters:** None written on disk (`Chapter 001` and `Chapter 002` are the only written files in `projects/novel-starward-saga/phase-1/section-1/part-1/`).
- **Later Areas within Chapter 002:**
  - Area 02 (lines 86, 90, 102–114) cites Hercules carrying both buckets on the yoke and Bison descending via the open ground. Unchanged; the Area 01 revision (lines 72, 80) makes the setup consistent with Area 02.
  - Area 04 (lines 232–262) cites Hercules standing on the verge near Ebrel before turning back to the cart and unloading the sacks. Unchanged; the Area 04 revision (line 230) makes the transition consistent.
- **Changed or removed cited facts:** None.

---

## 5. Recurring Patterns — 16-J Read 2 (Report-Only, Non-Blocking)

- **Openings & Closers (Areas 01–05):** Varied across all five blocks and matched to the Chapter Spec's planned opening/closing types (object/frost opener in 01; motion carry-over in 02; weather/ground contrast in 03; *in medias res* cart slide in 04; furrow/boot-ground opener in 05).
- **Repeated 3-word phrases across Chapter 002 (≥3 hits, ≥2 content words) & Section 1 (Ch 001) search:**
  - `"the other side"` — 8× in Ch 002 (Areas 01, 03, 04, 05); 2× in Ch 001.
  - `"other side of"` — 6× in Ch 002 (Areas 01, 03, 04, 05); 1× in Ch 001.
  - `"Hercules could see"` — 6× in Ch 002 (Areas 01, 02, 05); 0× in Ch 001.
  - `"enough to see"` — 4× in Ch 002 (Areas 02, 04); 0× in Ch 001.
  - `"the loose end"` — 4× in Ch 002 (Areas 03, 04); 0× in Ch 001.
  - `"people who had"` — 4× in Ch 002 (Area 04); 0× in Ch 001.
  - `"far enough to"` — 3× in Ch 002 (Areas 01, 04); 2× in Ch 001.
  - `"the open side"` — 3× in Ch 002 (Areas 01, 02); 1× in Ch 001.
  - `"ahead of him"` — 3× in Ch 002 (Areas 01, 03, 05); 1× in Ch 001.
  - `"against the wall"` — 3× in Ch 002 (Areas 02, 05); 1× in Ch 001.
  - `"all the way"` — 3× in Ch 002 (Areas 03, 05); 2× in Ch 001.
- **Fight shape:** N/A (no fight in Chapter 002).
- **New names met in Chapter 002 (unchanged by revision):** Hercules, Bison, Hedge Well, Greenhollow Cross, Skyvein Forest, Lowen Wray, Alder Bridge, Pasco Cobb, Rowantree Inn, Longsaw Mill, Kitto Hale, Senara Polglase, Jowan Angove, Neot Hosken, Cador Roskilly, Ebrel Tangye, Enyd Carrow, Newlyn Pengelly, *Thornweft*, Uthno Nancarrow, Alun Tredinnick.

---

## 6. Source & Read Log

- **Graph lookups:** `canon-graph/lookup/codes.tsv` (`1.1.1.002`, `S4`, `S6`); `canon-graph/lookup/names.tsv` (`Hedge Well`, `Greenhollow Cross`, `Hercules`, `Bison`, `Lowen`, `Pasco`, `Ebrel`, `Jowan`, `Neot`, `Newlyn`); `canon-graph/lookup/checks.tsv` (`Check 16`, `16-J`); `canon-graph/lookup/files.tsv` (`chapter-002-spec.md`, `Chapter 002`, `Chapter 001`).
- **Command, Agent & Guardrail files read directly:**
  - `.claude/commands/revise-chapter.md` (lines 1–220)
  - `.claude/agents/continuity-checker.md` (lines 1–237, 500–569)
  - `.claude/guardrails/tools/guardrail-canon-graph.md` (lines 1–101)
  - `.claude/guardrails/audit/guardrail-audit-gate-law.md` (lines 60–119, 321–400)
- **Specs & Ledgers read directly:**
  - `.claude/story-memory/phase-section-part-chapter-area-specs/phase-1/section-1/part-1/chapter-002-spec.md` (lines 1–131 + grep of all Area blocks/types)
  - `.claude/story-memory/phase-section-part-chapter-area-specs/phase-1/section-1/part-1/part-1-spec.md` (lines 1–60, 700–732)
  - `.claude/story-memory/ledger-worlds-calendar/_index.md` (lines 1–80)
- **Prose files read directly:**
  - Staged revised Chapter 002 (`Chapter_002_-_The_Well_at_First_Light_-_revision.md`, blob `ec5e63e100b6d95005dce70bb215b3b778172c34`, lines 1–310 in full)
  - Written Chapter 002 (`projects/novel-starward-saga/phase-1/section-1/part-1/Chapter 002 - The Well at First Light.md`, diffed in full against staged revision)
  - Written Chapter 001 (`projects/novel-starward-saga/phase-1/section-1/part-1/Chapter 001 - The Capital Waking.md`, lines 190–260 + Section-wide phrase search)

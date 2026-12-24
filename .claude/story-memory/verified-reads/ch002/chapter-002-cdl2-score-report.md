---
last_used: 2026-12-23
---
# Chapter 1.1.1.002 — Independent Revision CDL-2 Score Report

**Graph lookups:** `revise-chapter`, `area-scorer`, `cdl2`, `CDL-2`, `section-1-aggregate`, `chapter-002-spec`, `Chapter 002` (searched in `canon-graph/lookup/`; tracked graph predates this revision, so pinned source files were read directly).
**Branch / Commit:** `devin/1798009718-chapter-002` at `ed496b13481f9bb8fc8ba56daa011776ce6f9790`
**Scope:** Whole-chapter CDL-2 re-score under `.claude/commands/revise-chapter.md` Step 5 and `.claude/agents/area-scorer.md`, replacing the prior Chapter 002 contribution (8,601 words → 8,594 words; Section 1 running total 15,352 → 15,345 words).

---

## Read Spans and Blob Identities

| File | Blob SHA (`ed496b13`) | Exact Read Spans |
|---|---|---|
| `projects/novel-starward-saga/phase-1/section-1/part-1/Chapter 002 - The Well at First Light.md` | `ec5e63e100b6d95005dce70bb215b3b778172c34` | Lines 1–310 (full file; narrative body: A01 lines 14–82, A02 lines 86–144, A03 lines 152–202, A04 lines 208–262, A05 lines 270–310; header, `<!-- AREA NN -->` markers, `---` break marks, and italic date lines excluded) |
| `.claude/story-memory/phase-section-part-chapter-area-specs/phase-1/section-1/part-1/chapter-002-spec.md` | `c5f71304ed6048f26a1e3191cb4af60ff2d5fa6f` | Lines 1–131, 455–489, plus targeted lookup of Area 01–05 opening/closing types, novel elements, and CDL-2 emphasis (lines 121–467) |
| `.claude/story-memory/cdl2-density-tracking/phase-1/section-1-aggregate.md` | `5b518341f93c4aa28ebf7f30de73efe53c6a6bfc` (pre-edit) | Lines 1–184 (full file) |
| `.claude/skills/narration-content-density-law/SKILL.md` | `00280b0efa728d029c15d42b2debd8b2f867e3b5` | Lines 1–116, 350–548 |
| `.claude/commands/revise-chapter.md` | working tree at `ed496b13` | Lines 1–220 (full file) |
| `.claude/agents/area-scorer.md` | working tree at `ed496b13` | Lines 1–261 (full file) |
| `.claude/guardrails/_index.md` | working tree at `ed496b13` | Lines 1–111 |
| `.claude/guardrails/quality/guardrail-content-density-law.md` | working tree at `ed496b13` | Lines 1–59 (full file) |

## Changed Tracker Range

File: `.claude/story-memory/cdl2-density-tracking/phase-1/section-1-aggregate.md` (delivered as patch; not committed, pushed, or graph-refreshed):
- **Lines 77–80** (`## Counting method`): replaced `Added at 1.1.1.002` word counts (`8,601` → `8,594`; A01 `1,829` → `1,839`, A04 `1,686` → `1,669`; marked revised).
- **Line 96** (`## Per-Area scores`): replaced `1.1.1.002` row word count (`8,601` → `8,594`) and `Revised (Y or N)` (`N` → `Y`); no second Chapter 002 row appended.
- **Line 102** (`## Section 1 running aggregate`): updated Chapter 002 word count (`8,601` → `8,594`) and Section 1 total (`15,352` → `15,345`).
- **Line 184** (`## Aggregate history`): updated `1.1.1.002` history row to `15,345` words with revised A01/A04 counts.

---

## 1. Whole-Chapter CDL-2 Block (Part 35 Area 4.1a, Whole-Built Chapter)

```
═══════════════════════════════════════════════════════
CDL-2 CONTENT DENSITY — AREA SCORE (WHOLE-BUILT CHAPTER)
Section: 1 — Azure Sky and Gale
Reference: 1.1.1.002
Area: Part 1 / Chapter 002 — The Well at First Light (5 Area blocks: A01–A05)
Area Word Count: 8,594 (A01 1,839 / A02 1,711 / A03 1,697 / A04 1,669 / A05 1,678; 140 narrative paragraphs; whitespace-delimited narrative tokens only, excluding header, markers, break marks and date lines)
LENGTH PROFILE: words 8,594 — beside the spec's size target 15,000 (whole-chapter band 8,250–10,800; 0.55 T to 0.72 T), and the median of the last 5 Chapters 7,673 (2 scored Chapters: 6,751 and 8,594)
───────────────────────────────────────────────────────
★ COMBAT:                     1%
   NAMED MOVES & TECHNIQUES:  0%
★ CULTIVATION GROWTH:         6%
   TECHNOLOGY:               13%
★ LORE & WORLD-BUILDING:     59%
★ DIALOGUE & SOCIAL:         38%
   INFORMATION & INTRIGUE:   10%
   EMOTIONS:                 27%
   CHARACTER DEVELOPMENT:    16%
   TRAVEL & DISCOVERY:        4%
   POLITICAL & FACTION:       2%
───────────────────────────────────────────────────────
EVIDENCE (one quoted line from the Chapter for every category scored above 40%; a score above 40% with no quoted line is void):
   LORE & WORLD-BUILDING: "The first light had reached the tops of Skyvein Forest. That was the name travellers used for the trees above the village." (1.1.1.002, A01)
───────────────────────────────────────────────────────
CONTENT FLOOR (CDL2-P9), on the Chapter score:
   Categories with meaningful content: CULTIVATION GROWTH (6%), TECHNOLOGY (13%), LORE & WORLD-BUILDING (59%), DIALOGUE & SOCIAL (38%), INFORMATION & INTRIGUE (10%), EMOTIONS (27%), CHARACTER DEVELOPMENT (16%) — 7 (reference: 2)
   Primary category: LORE & WORLD-BUILDING 59% (reference: 40%)
   Result: AT OR ABOVE — information only
NAMED-MOVE RUN (CDL2-L6; Section 8: CDL2-L7): consecutive scored units in Section 1 at 0%
NAMED MOVES & TECHNIQUES, this Chapter included: 1
DISTINCT NAMED MOVES named in the Chapter: 0
PLANNED IN THE CONFIRMED SPEC (informational; the spec informs the report, never the rubric):
   CDL-2 emphasis across Area blocks:
     A01: LORE & WORLD-BUILDING; CHARACTER DEVELOPMENT; EMOTIONS
     A02: LORE & WORLD-BUILDING; DIALOGUE & SOCIAL INTERACTION; CHARACTER DEVELOPMENT
     A03: TECHNOLOGY; LORE & WORLD-BUILDING; CHARACTER DEVELOPMENT
     A04: DIALOGUE & SOCIAL INTERACTION; EMOTIONS; CHARACTER DEVELOPMENT
     A05: LORE & WORLD-BUILDING; EMOTIONS
   Novel elements carried: Setting description / World-building / Weather, climate, seasons → LORE & WORLD-BUILDING (59%); Dialogue → DIALOGUE & SOCIAL (38%); Technology, engineering scenes → TECHNOLOGY (13%); Interiority, POV → EMOTIONS (27%) / CHARACTER DEVELOPMENT (16%); Justice, hearings → POLITICAL & FACTION (2%); Chapter openings, Time passage/transitions, Humor, Sound/music, Food, Friendship/rivalry, Tension and stakes/irony, Moral choice/consequence, Chapter endings/cliffhangers, Foreshadowing/payoff/coincidence → not scored here.
───────────────────────────────────────────────────────
SECTION RUNNING AGGREGATE (all scored units to date in Section 1; non-provisional):
★ COMBAT:                     4% (4.08%) [target: 30–42–55%] [STATUS: WARN]
   NAMED MOVES & TECHNIQUES:  2% (2.20%) [target: 10–18–28%] [STATUS: WARN]
★ CULTIVATION GROWTH:         8% (8.20%) [target: 25–35–45%] [STATUS: WARN]
   TECHNOLOGY:               15% (14.76%) [target: 12–22–32%] [STATUS: ON TRACK]
★ LORE & WORLD-BUILDING:     63% (62.52%) [target: 42–55–65%] [STATUS: ON TRACK]
★ DIALOGUE & SOCIAL:         38% (37.56%) [target: 45–58–68%] [STATUS: WARN]
   INFORMATION & INTRIGUE:   10% (9.56%) [target: 12–22–32%] [STATUS: WARN]
   EMOTIONS:                 27% (27.00%) [target: 18–28–38%] [STATUS: ON TRACK]
   CHARACTER DEVELOPMENT:    13% (12.92%) [target: 18–28–38%] [STATUS: WARN]
   TRAVEL & DISCOVERY:        3% (3.12%) [target: 8–15–25%]  [STATUS: WARN]
   POLITICAL & FACTION:      10% (10.36%) [target: 18–28–38%] [STATUS: WARN]
[Section 1 units completed: 2 whole-built Chapters (9 Area blocks) | Word count: 15,345]
═══════════════════════════════════════════════════════
```

**Anchor Floor readings (flat ≥20%, per CDL2-P4; information only):**
- ★ COMBAT: 4% (4.08%) vs 20% line (margin -16) — below reference (Chapter-level note).
- ★ CULTIVATION GROWTH: 8% (8.20%) vs 20% line (margin -12) — below reference (Chapter-level note).
- ★ DIALOGUE & SOCIAL: 38% (37.56%) vs 20% line (margin +18) — at or above reference.
- ★ LORE & WORLD-BUILDING: 63% (62.52%) vs 20% line (margin +43) — at or above reference.

---

## 2. Voice and Variety Block (Report-Only, Whole Chapter)

| Pattern | What was read | Quoted lines | Count and method (only where the owning rule counts) |
|---|---|---|---|
| Lecturing (explanation runs) | No extended exposition or lecturing runs; world and craft details arrive through work and brief practical speech (Cador's crane pin, Newlyn's axle wear, Uthno's felling marks). | `"The pin goes through both cheeks. Push it from this side and you can lift the wheel out."` (1.1.1.002, A03) | Judged, not counted (16-K). |
| Even polish (texture and pace) | Steady, plain-spoken rhythm throughout, with pace tightening during the cart slide in A04 and slowing at the well (A01) and forest edge (A05). | `"He put up both hands. The first lean kept the corner from taking him with it."` (1.1.1.002, A04) | Judged, not counted (16-K). |
| Feelings named, not felt | Felt states are carried through physical restraint, breath, heat under the Seal, and hands on loads rather than named emotion words. | `"The heat rose under Hercules's calm. It had been there when he left the well, no more than something to work around."` (1.1.1.002, A02) | Judged, not counted (16-K). |
| One voice for everyone (narration and speakers; DF-1) | Speakers stay distinct in length and focus: Bison is brief and practical, Lowen is brisk and teasing, Jowan is defensive and loud, Newlyn is measured and concrete, Uthno is curt. | `"Have you put another leg under your table yet? I saw where the foot sits in the crack."` (1.1.1.002, A02) / `"That's the lad's doing,"` (1.1.1.002, A04) / `"The red on the trunks is for felling. Leave room on this side for the wood to come down,"` (1.1.1.002, A05) | Judged, not counted (16-K). |
| Speech (briefing speech, traded one-liners, unanswered lines; DF-2 to DF-4) | No briefing speech or traded one-liners; Hercules's flat question in A04 is answered by Newlyn's inspection rather than left hanging. | `"Has anyone looked at the axle?"` (1.1.1.002, A04) | Judged, not counted (16-K). |
| Openings and closers (across A01–A05 vs spec) | A01 opens on cut to another thread (`"The rope was white where it lay across the well stones."`) and closes on a small turn; A02 continues directly (`"The yoke shifted on the slope."`) and closes on a question left open; A03 opens on Day 2 time jump (`"Yesterday's frost had taken until the sun was up to leave the road."`) and closes resolved; A04 opens in medias res (`"The low cart was sliding across the rut."`) and closes on a turn/reveal; A05 opens on Day 3 time jump (`"The furrow was dry enough on top..."`) and closes on a question left open. | `"The rope was white where it lay across the well stones."` (1.1.1.002, A01) / `"The low cart was sliding across the rut."` (1.1.1.002, A04) / `"At the edge of his sight, where the trunks stood closer together, the forest went on."` (1.1.1.002, A05) | Matched against Chapter Spec §5.0 and Area 01–05 opening/closing types. |
| Recurring images and callbacks | Spec-planned motifs recur across blocks: Bison's face in the moving air (A01, A02, A05), Bison keeping back from still water (A01 well, A05 ditch), pale lines on Skyvein Forest trunks (A01, A05), and Jowan's knot carried from A03 into A04. | `"On the other side of the well Bison had his face to the moving air."` (1.1.1.002, A01) / `"Bison had his face into the wind."` (1.1.1.002, A02) / `"He turned his face into it and stood clear of the first trees."` (1.1.1.002, A05) | 16-J(i): Bison facing moving air appears 3 times (A01, A02, A05) — planned spec motif (`B39-L19-PLACE-99`). |
| Vocabulary (words a stranger might stop on; two-meaning words) | Plain vocabulary throughout; domain/craft terms are concrete and contextual (*yoke*, *staves*, *grist*, *verge*, *furrow*, *Thornweft*). Two-meaning words in context: *race* (mill-water channel, A03), *cheeks* (pulley-block sides, A03), *bed* (cart bed, A02–A05). | `"Water came over the wheel by the grist mill and slid off its boards into the race."` (1.1.1.002, A03) / `"The pin goes through both cheeks."` (1.1.1.002, A03) | Report-only; no count required. |

---

## 3. Chapter-Level CDL-2 Aggregate Block (Part 35 Area 4.2)

```
═══════════════════════════════════════════════════════
CDL-2 CHAPTER-LEVEL AGGREGATE — Chapter 002: The Well at First Light (Revised)
Chapter word count: 8,594
LENGTH PROFILE: Areas 5 (Area blocks) · words 8,594 — beside the spec bracket 4–6 Areas (band 8,250–10,800 words) and the median of the last 5 Chapters 4.5 Areas · 7,673 words
Section 1 aggregate to date (all scored units in Section 1: 1.1.1.001 + 1.1.1.002 revised, 15,345 words):
───────────────────────────────────────────────────────
★ COMBAT:                     4% → Section target: 30–42–55% [⚠ WARN]
   NAMED MOVES & TECHNIQUES:  2% → Section target: 10–18–28% [⚠ WARN]
★ CULTIVATION GROWTH:         8% → Section target: 25–35–45% [⚠ WARN]
   TECHNOLOGY:               15% → Section target: 12–22–32% [ON TRACK]
★ LORE & WORLD-BUILDING:     63% → Section target: 42–55–65% [ON TRACK]
★ DIALOGUE & SOCIAL:         38% → Section target: 45–58–68% [⚠ WARN]
   INFORMATION & INTRIGUE:   10% → Section target: 12–22–32% [⚠ WARN]
   EMOTIONS:                 27% → Section target: 18–28–38% [ON TRACK]
   CHARACTER DEVELOPMENT:    13% → Section target: 18–28–38% [⚠ WARN]
   TRAVEL & DISCOVERY:        3% → Section target: 8–15–25%  [⚠ WARN]
   POLITICAL & FACTION:      10% → Section target: 18–28–38% [⚠ WARN]
[⚠ WARN lines are shown for information; no correction is asked of the next Chapter]
═══════════════════════════════════════════════════════
```

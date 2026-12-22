# CDL-2 Running Aggregate — Phase 1 / Section 1: Azure Sky and Gale

**Governing Law:** Part 35 — Content Density Law CDL-2 (`narration-content-density-law`, Area 4.5)
**Guardrails in force:** `quality/guardrail-content-density-law.md` · `quality/guardrail-threshold-consultation.md`
**Maintained by:** Area Scorer (sole write set for this file)
**Established:** 2026-10-05
**Status:** OPEN

> **What this file is.** The word-count-weighted running Section aggregate required by Part 35
> Area 2.2 and Area 4.1a, plus the per-Area scores it is built from. Its canonical path is
> `.claude/story-memory/cdl2-density-tracking/phase-N/section-M-aggregate.md`
> (`quality/guardrail-content-density-law.md`); the Area Scorer creates the file for each later
> Section from the headings of this one at that Section's first scored Area. It is a tracking
> file, not novel output.
>
> **Every number below is a guide post, not a physical law**
> (`quality/guardrail-threshold-consultation.md`). Values are computed and reported whether
> they hold or not. No prose is ever padded to lift a category and no living beat cut to clear
> a High. Where reaching a number would make a scene mechanical, that conflict is itself the
> finding and is shown to the author as information.

---

## Counting method

The method used for every figure in this file is stated so a second pass can be compared:

1. **Word count** = whitespace-delimited token count of the **narrative body only** of the
   scored Area or whole-built Chapter. Exclude the Title Page, Chapter and Area header
   blocks, date lines, horizontal rules, break marks and HTML comments. Hyphenated
   compounds and possessives count as one token each. Italic asterisks and ellipses
   alone do not count as tokens.
2. **Category density** = Part 35 Area 2.1 Step 1/Step 2 procedure. Divide the scored unit
   into thematic content blocks by word extent, then score each of the eleven categories
   as the proportion of the scored unit's word count **meaningfully engaged** in that category.
   Per **CDL2-P2/P5** the categories are **lenses, not buckets** — a word counted toward one
   category is never withheld from another, and totals routinely exceed 100%.
3. **Section aggregate** = Part 35 Area 2.2 weighted formula,
   `Σ(wordcount_i × score_i) / Σ(wordcount_i)`, over the Areas of the Section. A Chapter
   aggregate is the same formula over the Areas of one Chapter. It runs on the whole-number Area
   scores of the table below and the result is rounded to the nearest whole point. A whole-built
   Chapter holds one row and enters the formula once, weighted by its own word count (Part 35
   Area 4.1a as amended 2026-10-07).
4. **Reading conventions held fixed pass to pass.** These state how the Area 1.2 definitions
   were read when the first Area was scored. They add no rule, category or weight, and a later
   pass reads the same way so that figures stay comparable:
   - A word counts toward every category it meaningfully engages (CDL2-P2). Full engagement
     counts in full; partial engagement (a passage that touches the category only in part)
     counts at partial weight, about half unless stated below; no engagement counts zero.
   - **LORE & WORLD-BUILDING:** places, peoples, infrastructure and daily texture rendered in
     use (setting, weather, the city waking, the old wire as part of the world's fabric). A
     character's own stance or movement does not count.
   - **Solo practice with no foe (forms, breath, one cut):** COMBAT counts the sword-work at
     partial weight (about 60 to 90%, because no foe is present and nothing is struck);
     CULTIVATION GROWTH counts breath work and qi use in full and weapon forms at half, because
     nothing advances; NAMED MOVES & TECHNIQUES counts the named move's three layers (the state
     before, the act, the aftermath) in full and unnamed forms at about 20%.
   - **TRAVEL & DISCOVERY:** movement through the world, including a traveller seen on a road,
     and a character's first encounter with the unknown. A stationary survey of a known home
     reads as LORE & WORLD-BUILDING.
   - **CHARACTER DEVELOPMENT:** change, choice and cost shown on the page. A character
     established at his entry state, with a contradiction planted and no change shown, scores low.
   - **EMOTIONS:** felt state carried by body, sense and hesitation counts in full; the steady
     rhythm of a grounded scene counts at half; description of the world counts zero.
   - **CDL2-P9 floor:** a category counts as meaningful content when a distinct passage of about
     100 words (about 5% of a 2,000-word Area) engages it.
   - **Added at 1.1.1.001 (whole-built Chapter, 2026-12-23):** Scored as one Chapter-level unit
     (6,751 words across 113 narrative paragraphs in 4 Area blocks: A01 1,729; A02 1,680;
     A03 1,680; A04 1,662; date line, headers, horizontal rules and `<!-- AREA NN -->` markers
     excluded, matching `chapter_builder.py` `_words`). Solo sword-work in A01 follows the
     partial-weight convention above; Ruan Fenner's reported qi cut and yard drills in A04
     count lightly under COMBAT and CULTIVATION GROWTH; Valia's *Practised Hand* in A03 counts
     under NAMED MOVES & TECHNIQUES and CULTIVATION GROWTH with minor COMBAT weight (0.15) for
     closing a small household hurt; Varya's unfinished mechanism in the Peg Room (A03) counts
     under TECHNOLOGY (0.75) and LORE & WORLD-BUILDING (0.80). COMBAT (572.2 / 6,751 = 8.48%)
     sits 0.02 below the 8.50 rounding line and records as 8%.

---

## Per-Area scores

| Area | Chapter | Words | Combat | Named Moves | Cultivation Growth | Technology | Lore & World-Building | Dialogue & Social | Information & Intrigue | Emotions | Character Development | Travel & Discovery | Political & Faction | P9 floor | Named-Move run | Date scored | Revised (Y or N) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1.1.1.001 (whole-built Chapter, 4 Area blocks) | 1.1.1.001 | 6,751 | 8% | 5% | 11% | 17% | 67% | 37% | 9% | 27% | 9% | 2% | 21% | AT OR ABOVE (10 meaningful; primary Lore 67%) | 0 (2 distinct) | 2026-12-23 | N |

---

## Section 1 running aggregate

**PROVISIONAL** (1 whole-built Chapter scored: `1.1.1.001`, 4 Area blocks, 6,751 words). Until the first Chapter of Section 1 has closed, the Section running aggregate is provisional and information only: figures and target ranges are shown with no `ON TRACK` or `WARN` mark and no Anchor Floor trend noted (Part 35 Area 4.1).

**Enforcement grain.** Part 35's pyramid puts **Level 2 (Area) at record-and-display with no
enforcement**, and **CDL2-P3** frees individual Areas from carrying any specific percentage.
**No level fails a Section. At Level 4, at Section-close, a floor category below 20% is shown
as below the reference line.**

**Anchor Floor status (the flat ≥20%, per CDL2-P4 — PROVISIONAL, figures only):**

| ★ Floor category | Aggregate | ≥20% floor | Margin | Status at this grain |
|---|---|---|---|---|
| ★ COMBAT | 8% (8.48%) | 20% | -12 | PROVISIONAL (information only; no mark before first Chapter closes) |
| ★ CULTIVATION GROWTH | 11% (11.05%) | 20% | -9 | PROVISIONAL (information only; no mark before first Chapter closes) |
| ★ DIALOGUE & SOCIAL | 37% (37.21%) | 20% | +17 | PROVISIONAL (information only; no mark before first Chapter closes) |
| ★ LORE & WORLD-BUILDING | 67% (66.58%) | 20% | +47 | PROVISIONAL (information only; no mark before first Chapter closes) |

*The Anchor Floor line is the flat ≥20% and that is what the table uses.*

**Running aggregate, all eleven categories** (information only — PROVISIONAL, figures only). Aggregate is the
word-count-weighted figure of Part 35 Area 2.2. Low, Anchor and High are the
Section 1 targets of Part 35 Area 3.2. Status marks begin once the first Chapter of Section 1 has closed.

| Category | Aggregate | Low | Anchor | High | Status (ON TRACK or WARN) |
|---|---|---|---|---|---|
| ★ COMBAT | 8% | 30% | 42% | 55% | PROVISIONAL (no mark) |
| NAMED MOVES & TECHNIQUES | 5% | 10% | 18% | 28% | PROVISIONAL (no mark) |
| ★ CULTIVATION GROWTH | 11% | 25% | 35% | 45% | PROVISIONAL (no mark) |
| TECHNOLOGY | 17% | 12% | 22% | 32% | PROVISIONAL (no mark) |
| ★ LORE & WORLD-BUILDING | 67% | 42% | 55% | 65% | PROVISIONAL (no mark) |
| ★ DIALOGUE & SOCIAL | 37% | 45% | 58% | 68% | PROVISIONAL (no mark) |
| INFORMATION & INTRIGUE | 9% | 12% | 22% | 32% | PROVISIONAL (no mark) |
| EMOTIONS | 27% | 18% | 28% | 38% | PROVISIONAL (no mark) |
| CHARACTER DEVELOPMENT | 9% | 18% | 28% | 38% | PROVISIONAL (no mark) |
| TRAVEL & DISCOVERY | 2% | 8% | 15% | 25% | PROVISIONAL (no mark) |
| POLITICAL & FACTION | 21% | 18% | 28% | 38% | PROVISIONAL (no mark) |

---

## Advisory notes

*(No advisory note yet.)* One row for each Advisory WARN and each documented Section Override (Part 35 Area 2.3 and Area 2.4). Information only.

| Date | Section | Category | Target (Low–Anchor–High) | Actual or override value | Approval reference | Justification |
|---|---|---|---|---|---|---|

---

## Findings routed to the orchestrating command for author consultation

Per `quality/guardrail-threshold-consultation.md`: identified, not remedied. No pipeline agent
holds `AskUserQuestion`.

*No findings yet.*

---

## Forward projection

**No numeric forecast is issued until a confirmed Chapter Spec lists Areas to project from.** A projection is
computable only from specced Areas; any Section-close percentage produced without a plan to
project from would be **invented rather than computed**, and stating one would misrepresent its
basis. **Chapter grain is Level 3 (a CDL-2 note); no level fails a Section.** Where a projection is made,
both default conventions are reported for every category where they disagree, per the
reporting-honesty rule:

- **Reading A — STRICT (zero-default):** any Area whose spec row names no value for a category
  is projected at **0%** for it.
- **Reading B — RESIDUAL (non-zero default):** unnamed Areas carry a small residual, seeded from
  measured values of the Areas already scored.

The category values assigned to unwritten Areas are the scorer's estimates, not measurements —
projected figures show direction, not fact.

*No projection recorded yet.*

---

## Aggregate history

| Date | Area added | Areas scored | Section words | Note |
|---|---|---|---|---|
| 2026-12-23 | 1.1.1.001 (whole-built Chapter, 4 Area blocks) | 1 unit (4 Area blocks) | 6,751 | First scored Chapter of Section 1 (provisional aggregate); A01 1,729 / A02 1,680 / A03 1,680 / A04 1,662; 2 distinct Named Moves (*Burnished Envelop*, *Practised Hand*); COMBAT 8.48% rounds to 8%. |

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
   - **Added at 1.1.1.002 (whole-built Chapter, revised 2026-12-23):** Scored as one Chapter-level unit
     (8,594 words across 140 narrative paragraphs in 5 Area blocks: A01 1,839; A02 1,711;
     A03 1,697; A04 1,669; A05 1,678; title block, date lines, horizontal rules and
     `<!-- AREA NN -->` markers excluded; replaces prior 8,601-word pass). No combat or Named Moves occur (COMBAT 1% from
     brief power-state checks, physical cart-hazard intervention in A04 and forest-edge
     caution in A05; NAMED MOVES & TECHNIQUES 0%, 0 distinct). CULTIVATION GROWTH (6%)
     captures the Level-Once qi readings and the felt Olympus Suppression Seal pressure
     in A01, A02 and A04. TECHNOLOGY (13%) captures ordinary village craft and mechanical
     repair, led by the oak-post crane repair in A03 and the worn-axle inspection in A04.
     POLITICAL & FACTION (2%) reflects only the informal lane hearing and mention of the
     hall in A04.
   - **Added at 1.1.1.003 (whole-built Chapter, 2026-12-24):** Scored as one Chapter-level unit
     (10,364 words across 210 narrative paragraphs in 6 Area blocks: A01 1,831; A02 1,707;
     A03 1,816; A04 1,679; A05 1,661; A06 1,670; title block, date lines, horizontal rules,
     break marks and `<!-- AREA NN -->` markers excluded). Areas 01–03 carry the back-dated
     Brackenhold ambush on the lower road (COMBAT 47%, NAMED MOVES & TECHNIQUES 20% with 14
     distinct Named Moves including *Practised Hand* in A04, resetting the Named-Move run to 0).
     CULTIVATION GROWTH (13%) captures soul-sense readings, Warrior/Ruler realm pressure,
     *Axefall Decree* casting drain and *Practised Hand* qi healing, with no breakthrough.
     TECHNOLOGY (17%) captures the shared workbench, brass relay collar, *Hourline* slips,
     *First Grip* sleeves, *Brightwater Wash* bottles and wire-clamp forensics across A04–A06.
     POLITICAL & FACTION (26%) and INFORMATION & INTRIGUE (23%) reflect the deniable border
     raid, wire-clamp leak, Signet Court governance and Varys's ruling not to tell Gale yet.
   - **Revision to 1.1.1.003 (2026-12-23):** Area 04 is now 1,680 words and the Chapter is 10,365 words. The two wording changes did not receive a new CDL-2 score; percentages and category counts remain from the original score.

   - **Added at 1.1.1.004 (whole-built Chapter, 2026-12-24):** 10,198 words across 277 narrative paragraphs in six Area blocks; the scorer excluded date lines, headings, markers and break marks. See [Chapter 004 CDL-2 report](../../verified-reads/ch004/chapter-004-cdl2-score-report.md) for evidence and Voice and Variety.

---

## Per-Area scores

| Area | Chapter | Words | Combat | Named Moves | Cultivation Growth | Technology | Lore & World-Building | Dialogue & Social | Information & Intrigue | Emotions | Character Development | Travel & Discovery | Political & Faction | P9 floor | Named-Move run | Date scored | Revised (Y or N) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1.1.1.001 (whole-built Chapter, 4 Area blocks) | 1.1.1.001 | 6,751 | 8% | 5% | 11% | 17% | 67% | 37% | 9% | 27% | 9% | 2% | 21% | AT OR ABOVE (10 meaningful; primary Lore 67%) | 0 (2 distinct) | 2026-12-23 | N |
| 1.1.1.002 (whole-built Chapter, 5 Area blocks) | 1.1.1.002 | 8,594 | 1% | 0% | 6% | 13% | 59% | 38% | 10% | 27% | 16% | 4% | 2% | AT OR ABOVE (7 meaningful; primary Lore 59%) | 1 (0 distinct) | 2026-12-23 | Y |
| 1.1.1.003 (whole-built Chapter, 6 Area blocks) | 1.1.1.003 | 10,365 | 47% | 20% | 13% | 17% | 35% | 44% | 23% | 22% | 14% | 4% | 26% | AT OR ABOVE (10 meaningful; primary Combat 47%) | 0 (14 distinct) | 2026-12-24 | Y |
| 1.1.1.004 (whole-built Chapter, 6 Area blocks) | 1.1.1.004 | 10,198 | 58% | 31% | 19% | 7% | 40% | 43% | 5% | 24% | 20% | 9% | 4% | AT OR ABOVE (primary Combat 58%) | 0 (22 distinct) | 2026-12-24 | N |

---

## Section 1 running aggregate

Four completed whole-built Chapters scored: `1.1.1.001` (4 Area blocks, 6,751 words), `1.1.1.002` (5 Area blocks, 8,594 words, revised), `1.1.1.003` (6 Area blocks, 10,365 words, revised), and `1.1.1.004` (6 Area blocks, 10,198 words) — 35,908 words total across 21 Area blocks. Running figures and status marks are advisory (Part 35 Areas 2.3 and 4.1).

**Enforcement grain.** Part 35's pyramid puts **Level 2 (Area) at record-and-display with no
enforcement**, and **CDL2-P3** frees individual Areas from carrying any specific percentage.
**No level fails a Section. At Level 4, at Section-close, a floor category below 20% is shown
as below the reference line.**

**Anchor Floor readings (flat ≥20%, per CDL2-P4; information only):**

| ★ Floor category | Aggregate | ≥20% floor | Margin | Status at this grain |
|---|---|---|---|---|
| ★ COMBAT | 32% (31.78%) | 20% | +12 | At or above reference |
| ★ CULTIVATION GROWTH | 13% (12.65%) | 20% | -7 | Below reference |
| ★ DIALOGUE & SOCIAL | 41% (40.96%) | 20% | +21 | At or above reference |
| ★ LORE & WORLD-BUILDING | 48% (48.18%) | 20% | +28 | At or above reference |

*The Anchor Floor line is the flat ≥20% and that is what the table uses.*

**Running aggregate, all eleven categories** (information only). Aggregate is the
word-count-weighted figure of Part 35 Area 2.2. Low, Anchor and High are the
Section 1 targets of Part 35 Area 3.2. Status marks begin once the first Chapter of Section 1 has closed.

| Category | Aggregate | Low | Anchor | High | Status (ON TRACK or WARN) |
|---|---|---|---|---|---|
| ★ COMBAT | 32% | 30% | 42% | 55% | ON TRACK |
| NAMED MOVES & TECHNIQUES | 16% | 10% | 18% | 28% | ON TRACK |
| ★ CULTIVATION GROWTH | 13% | 25% | 35% | 45% | WARN (below Low) |
| TECHNOLOGY | 13% | 12% | 22% | 32% | ON TRACK |
| ★ LORE & WORLD-BUILDING | 48% | 42% | 55% | 65% | ON TRACK |
| ★ DIALOGUE & SOCIAL | 41% | 45% | 58% | 68% | WARN (below Low) |
| INFORMATION & INTRIGUE | 12% | 12% | 22% | 32% | ON TRACK |
| EMOTIONS | 25% | 18% | 28% | 38% | ON TRACK |
| CHARACTER DEVELOPMENT | 15% | 18% | 28% | 38% | WARN (below Low) |
| TRAVEL & DISCOVERY | 5% | 8% | 15% | 25% | WARN (below Low) |
| POLITICAL & FACTION | 13% | 18% | 28% | 38% | WARN (below Low) |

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
| 2026-12-23 | 1.1.1.002 (whole-built Chapter, 5 Area blocks, revised) | 2 units (9 Area blocks) | 15,345 | Revised second scored Chapter of Section 1 (replaces prior 8,601-word pass; non-provisional aggregate); A01 1,839 / A02 1,711 / A03 1,697 / A04 1,669 / A05 1,678; 0 distinct Named Moves (run = 1); Lore & World-Building ON TRACK (63%). |
| 2026-12-24 | 1.1.1.003 (whole-built Chapter, 6 Area blocks) | 3 units (15 Area blocks) | 25,709 | Third scored Chapter of Section 1 (non-provisional aggregate); A01 1,831 / A02 1,707 / A03 1,816 / A04 1,679 / A05 1,661 / A06 1,670; 14 distinct Named Moves (run reset to 0); ★ COMBAT crosses above 20% Anchor Floor (21.38%); ★ CULTIVATION GROWTH remains below 20% reference (10.13%, Chapter-level note). |
| 2026-12-23 | 1.1.1.003 (whole-built Chapter, revised) | 3 units (15 Area blocks) | 25,710 | Area 04 gains one word; count update only, with no re-score. |
| 2026-12-24 | 1.1.1.004 (whole-built Chapter, 6 Area blocks) | 4 units (21 Area blocks) | 35,908 | 22 distinct Named Moves (run 0); Chapter Combat 58% and Named Moves 31% above High; Section Cultivation Growth 13% below the 20% reference line. |

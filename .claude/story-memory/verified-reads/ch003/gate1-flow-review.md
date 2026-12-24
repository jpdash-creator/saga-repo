---
last_used: 2026-12-23
---
# Gate 1 Flow Review — Check #16, Dimension 16-J

- **Chapter:** Starward Saga, Chapter 003 — *The Lone Banner* (`1.1.1.003`, CONFIRMED v1.3, whole build)
- **Repo baseline:** `jpdash-creator/saga-repo`, `main` at `bb03af8` (report-only; no repository files edited)
- **Audited manuscript:** `chapter-003-edited.md` (451 lines; git blob SHA `d4bfdb2efba1f992d2ba7142bbe8e735314fddc1`)
- **Graph lookups:** `create-chapter`, `continuity-checker`, `1.1.1.003`, `Check #16`, `16-J`, `guardrail-audit-gate-law`
- **Verdict:** **PASS** (0 unplanned blocking breaks; nonblocking craft observations and Section-wide phrase searches reported below)

---

## Read 1 — Whole-Chapter Flow, Seams, Breaks, Dates, and Character State

### Structural Markers, Breaks, and Date Lines
All planned structural elements match `chapter-003-spec.md` (Scene Map §5.0) and `plan-mode.md`:
- **Hidden markers:** `<!-- AREA 01 -->` (L1), `<!-- AREA 02 -->` (L65), `<!-- AREA 03 -->` (L133), `<!-- AREA 04 -->` (L227), `<!-- AREA 05 -->` (L307), `<!-- AREA 06 -->` (L379) — all six present, in order, once each, none inside a paragraph, no printed Area titles.
- **Date lines:**
  - L3: `*Year 1246, Ulenor, Nuvil, Day 8*` (PD -19, flashback, S8 Areas 01–03; not repeated at Area 02 or Area 03).
  - L231: `*Year 1247, Ilovany, Nuvil, Day 2*` (PD 2, present-time cut to capital thread, S9–S10 Areas 04–06; not repeated at Area 05 or Area 06).
- **Visible breaks (`---`):** L67 (01→02 POV shift), L135 (02→03 POV shift), L229 (03→04 scene/date cut), L309 (04→05 same-day scene change), L381 (05→06 POV shift).
- **Intra-scene skips (`* * *`) in Area 04 (S9):** Exactly three, placed as planned (`chapter-003-spec.md:467`):
  - L259 (after anchor 2: yard-door credit and next patient)
  - L281 (after anchor 3: Chapter 001's finding closed and recorded)
  - L299 (after anchor 4: first clean *Hourline* slips)

### Seam-by-Seam Verification
1. **Chapter 002 close → Chapter 003 Area 01 (`1.1.1.002` L310 → `1.1.1.003` AREA 01 L3–L5):** **PASS.** Chapter 002 closes on PD 3 in spring sunlight at the village hedge/forest edge (Hercules POV). Chapter 003 opens with a lawful dated flashback (`*Year 1246, Ulenor, Nuvil, Day 8*`) on frost, breath clouds, and four heavy wagons on the lower road (Ansel Roke POV). Clean contrast, no village-edge carry-over.
2. **AREA 01 → AREA 02 (Roke → Stoll, S8 continued; L61–L63 → L67–L69):** **PASS.** Area 01 ends as the alarm guard blows his brass horn once; Area 02 opens in the exact same instant (*"The brass note was still ringing in the frozen air when Hadric Stoll stepped clear of the leaf screen and took the road."*). No event replay, no gap, live tension maintained.
3. **AREA 02 → AREA 03 (Stoll → Tregear, S8 continued; L117–L131 → L135–L137):** **PASS.** Area 02 ends on the patrol's answering horn, Rask's count (*"Eight. Four pairs, and a captain."*), and Stoll hauling the first chest; Area 03 opens in motion as Tregear runs at the tail of her four pairs and pair one's senior lowers his brass horn. No event replay, no gap, live tension maintained.
4. **AREA 03 → AREA 04 (S8 → S9 chronological cut; L225 → L229–L233):** **PASS.** Lawful cut from the PD -19 flashback's open question to PD 2 at the Signet Court's yard door, anchored by `---` and `*Year 1247, Ilovany, Nuvil, Day 2*`.
5. **AREA 04 → AREA 05 (S9 → S10 same-day break; L301–L305 → L309–L311):** **PASS.** Same-day jump (~1 hour, from "the hour before mid-morning" to "By mid-morning"), anchored by `---`, no repeated date line, yard queue cleared, sealed note to Aalia already dispatched.
6. **AREA 05 → AREA 06 (Valia → Kade, S10 continued; L373–L377 → L381–L383):** **PASS.** Area 05 ends as three pairs of boots stop outside the far leaves and the door opens ahead of Kade, Crowe, and Varys; Area 06 opens at that exact instant (*"Ossian Kade crossed the threshold of the Signet Court first..."*). No gap, no recap, live tension maintained.
7. **Chapter 003 close → Chapter 004 opening (`1.1.1.003` AREA 06 L447–L451 → `chapter-004-spec.md` Area 01):** **PASS.** Chapter 003 closes on PD 2 late mid-morning with Valia leaving unannounced by the yard door for the kingdom hospital, Roke alive and wounded, the mine clerk dead in the night, crates sent to Sapphire Ascent, Gale not told, and the road leak unresolved — matching Chapter 004's carry-in state.

### Minor Nonblocking Continuity / Seam Observations (Not Blocking Breaks)
- **Mine clerk's position (AREA 02 L93 vs. AREA 03 L211):** In AREA 01 L57 the clerk drops between the axles under the second wagon; in AREA 02 L93 a raider hooks him out and strikes him, *"leaving him gasping and curled in the verge"*; in AREA 03 L211 *"Under the second wagon, the mine clerk lay curled and pale"*. Minor spatial drift (verge vs. under the second wagon) — easily explained or tightened in a polish pass, not a blocking seam break.
- **Valia's leather case at Chapter 004 handoff (AREA 06 L447 vs. `chapter-004-spec.md:27`):** Chapter 004's carry-in notes Valia leaving "with her worn leather case"; AREA 06 L447 shows her setting the pitcher down and walking to the yard door without mentioning the case. Nonblocking (she can collect it at the door/yard).

---

## Read 2 — Sameness Patterns, Openings/Closers, Register, Repeated Figures/Phrases, Fight Shapes (Report-Only)

### Openings and Closings
- **Openings:** Well varied across the six Areas — winter road/wagons in motion (AREA 01 L5), sound-anchored POV handoff (AREA 02 L69), running patrol handoff (AREA 03 L137), sensory doorway/weather (AREA 04 L233), sunlight/time shift (AREA 05 L311), threshold entry/tactical scan (AREA 06 L383). Distinct from Chapter 002's pastoral forest-edge close (L310).
- **Closing-pattern echo:** Three Areas close on a `"nobody [in/on place] knew / could answer"` negative-knowledge frame:
  - AREA 03 L225: *"Nobody on the lower road knew who they were, or how they had known where the caravan would be at dusk."*
  - AREA 04 L305: *"...and nobody in the Signet Court knew what had happened on the lower road twenty-one days before."*
  - AREA 06 L451: *"...and the one question nobody in the Signet Court could answer: who had stepped out of the Skyvein Forest, and how they had known the road."*
  (The dramatic irony and open question are spec-planned; the repeated syntactic frame is flagged for author awareness.)

### Repeated Figures and Three-Word+ Phrases (with Section Chapters 001 & 002 Search)
- **`"quiet absence of the unawakened"`** — AREA 01 L25 (Roke POV) and AREA 04 L265 (Valia POV). Exact 5-word repeat across two different viewpoints. (Ch 001: 0; Ch 002: 0.)
- **`"between his thumb and forefinger"`** — AREA 04 L283 (Cog turning a brass relay collar) and AREA 06 L387 (Crowe turning a carved wooden counter). (Ch 001: 0; Ch 002: 0.)
- **`"warm, shadowless light"`** — AREA 04 L233 and AREA 06 L385. (Ch 001: 0; Ch 002: 0.)
- **`"wet cobbles and horse harness"`** — AREA 04 L233 and AREA 05 L371. (Ch 001: 0; Ch 002: 0.)
- **`"in one sweep"`** — AREA 03 L143 (Tregear) and AREA 06 L385 (Kade). (Ch 001: 0; Ch 002: 0.)
- **`"without a word"`** — AREA 04 L273, AREA 05 L371, AREA 06 L449. (Ch 001: 0; Ch 002: 0.)
- **`"voice flat and..."`** — AREA 03 L149 (*"voice flat and clear"*), AREA 06 L401 (*"voice flat and exact"*), AREA 06 L427 (*"voice flat and heavy"*). (Ch 001: 0; Ch 002: 0.)
- **`"frozen mud"`** — 5× in S8: AREA 01 L5, L47; AREA 02 L93; AREA 03 L189, L211. (Ch 001: 0; Ch 002: 0.)
- **`"did not look"`** — AREA 02 L71, L83; AREA 04 L255. (Ch 001: 1 at L256; Ch 002: 0.)
- **`"one breath"`** — AREA 03 L157. (Ch 001: 0; Ch 002: 2 at L128, L220.)
- **`"And if it came tomorrow"`** — 4× in S10: AREA 05 L329, L343, L361; AREA 06 L437. Planned collective-code refrain, not a fault.

### Register and Fight Shapes
- **Register:** Clean differentiation across POVs and pacing bands — Fast combat in S8 (Roke's defensive urgency → Stoll's cold tactical speed → Tregear's disciplined command), Slow working morning in S9 (Valia's quiet competence), Medium council/briefing in S10 (Valia's open table → Kade's clipped military exactness).
- **Fight shapes:** S8 is the novel's first fight (no prior fight in Chapters 001–002 to repeat). Its three Areas progress through distinct tactical shapes matching `chapter-003-spec.md`: overwhelmed escort ambush (AREA 01), objective-driven chest seizure (AREA 02), and disciplined defensive shield-wall stand broken by a single Cast signature (AREA 03).

---

## Read 3 — New Names Actually Met (First On-Page Occurrence in Chapter 003)

- **People:** Ansel Roke (`1.1.1.003` AREA 01 L7), Hadric Stoll (AREA 02 L69), Wulfric Rask (AREA 02 L73), King Osgar Brack (AREA 02 L77), Captain Elowen Tregear (AREA 03 L137), Marshal-Lieutenant Isolde Farrow (AREA 04 L235), Clerk Tamsin Holt (AREA 04 L261), Grand Artificer Bramwell Cog (AREA 04 L283), Grandmaster Yun Ashvale (AREA 05 L313), Grand Marshal Ossian Kade (AREA 06 L383), Marshal-Lieutenant Bastion Crowe (AREA 06 L387). *(Returning from Ch 001: Valia, Varys, Aalia, Aeries, Gale.)*
- **Factions / Kingdoms / Orders:** Redhaft Vanguard (AREA 02 L71), Brackenhold (AREA 02 L77), Skysworn (AREA 03 L139), Azure Guard (AREA 04 L241), Iron Dawn (AREA 04 L253), Nine Halls (AREA 05 L313).
- **Places:** lower road / lower ford (AREA 01 L5), Bluecleft shard mine (AREA 01 L7), Skyvein Forest (AREA 01 L7), Signet Court (AREA 04 L233), Sapphire Ascent (AREA 05 L337), kingdom hospital (AREA 06 L395). *(Returning from Ch 001: Azorion, Sword Court, Aerie Palace.)*
- **Named Items:** *Hourline* (AREA 04 L293), *First Grip* (AREA 05 L337), *Brightwater Wash* (AREA 05 L337).
- **Named Moves:** *Rushing Axeblade* (AREA 01 L45), *Levering Hookpull* (AREA 01 L47), *Shoulder Hammer* (AREA 01 L49), *Hide Brace* (AREA 01 L51), *Keen Axeblade* (AREA 01 L55), *Brawnhaft* (AREA 02 L75), *Rubble Axefall* (AREA 02 L75), *Subjugating Hookback* (AREA 02 L83), *Staticsnatch* (AREA 02 L93), *Unmoving Backbrace* (AREA 03 L157), *Angled Counterguard* (AREA 03 L157), *Level Swipe* (AREA 03 L161), ***Axefall Decree*** (AREA 03 L185). *(Returning from Ch 001: *Practised Hand*, AREA 04 L245.)*

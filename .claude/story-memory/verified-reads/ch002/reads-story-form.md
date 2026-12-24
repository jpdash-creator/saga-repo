---
last_used: 2026-12-23
---
# Lane (c) Grounding Report — Chapter 1.1.1.002 (*The Well at First Light*)

**Repository:** `jpdash-creator/saga-repo` at `main` (`6a5b675`, clean worktree)  
**Mode:** Read-only grounding read (no repo writes)  
**Expansion triggers (`guardrail-forced-read-discipline.md`):** Expansions: none (no canon skill, guardrail, manifest, or ledger changed after Chapter Spec 002 v1.2 confirmation on `2026-12-23`; `canon-graph/unresolved.tsv` has no hit in Chapter 002's routed sources).

**Graph lookups:** `canon-graph/lookup/parts.tsv` (Parts 2, 3, 28, 30, 36, 38, 41); `canon-graph/lookup/files.tsv` (`section-1-spec.md`, `part-1-spec.md`, `ledger-worlds-calendar/_index.md`, `phase-section-part-chapter-area-specs/_index.md`); `canon-graph/lookup/areas.tsv` (Parts 2, 3, 28, 29, 30, 36, 38, 41 `defines`); `canon-graph/lookup/rules.tsv` (Part 2 Rule 6.3.4a, Part 28 Rules 18.7 & 20.9, Part 29 Rules 29.12.1.3 & 29.2.*, Part 30 Rules, Part 36 Rule 26.2.5, Part 38 Rules 2.4.12, 2.4.13, 9.1.1 & 9.9.2, Part 41 Rules); `canon-graph/lookup/codes.tsv` (`P30-L*`); `canon-graph/unresolved.tsv`.

---

## 1. Verified Read Log

Every `cache` entry below was verified against `.claude/story-memory/verified-reads/ch001/2026-12-22-chapter-001-gate-1-seed.json` (`status: eligible`, `completion: complete`), confirming exact repo-relative path, `git rev-parse HEAD:<path>` == `git hash-object --no-filters -- <path>` == recorded `blob_sha`, clean git index, and full inclusive range coverage for the required routed Areas.

| Path | Git Blob SHA | Inclusive Line Ranges | Coverage | Completion | Provenance / Notes |
|---|---|---|---|---|---|
| `AGENTS.md` | `14c59069da20fabcf4964716e833bca97cd470a5` | `1–28` | direct (full) | complete | Session rule injection + HEAD verified |
| `.claude/commands/create-chapter.md` | `e18676c3246097e168aad8c2f663072746988562` | `1–464` | direct (full) | complete | Invalidated in ch001 cache (`7ab4d06d` -> `e18676c3`) |
| `.claude/guardrails/audit/guardrail-forced-read-discipline.md` | `fe0d6b1efb6bab0a7698729110a15d5de11aaa38` | `1–217` | direct (full) | complete | Invalidated in ch001 cache (`4ed0a13f` -> `fe0d6b1e`) |
| `.claude/guardrails/audit/guardrail-audit-gate-law.md` | `4ca81a6fb1cf37572797e6ad12b1b8dbde66419e` | `1–114`, `321–415` | direct (routed) | complete | Invalidated in ch001 cache (`a0c2271d` -> `4ca81a6f`); 24-check list + Whole-Chapter Gate 1 |
| `.claude/guardrails/ledger/guardrail-story-spec-law.md` | `155fafec287f08dcbc1336675ca3894f26d60c09` | `1–46` | direct (routed) | complete | Spec chain, authority model, clean body, lifecycle |
| `.claude/guardrails/quality/guardrail-level-once.md` | `93ee92e2e64e32e60064e6a7f9534284ec684205` | `1–29` | direct (full) | complete | Check #8 element 8-V |
| `.claude/guardrails/quality/guardrail-plain-language.md` | `b44d9e98780dc7e22b0dbb74f43410acc2fe94ec` | `1–279` | direct (routed) | complete | Directness (22-D), plain vocabulary, speech rules, Check #22 table |
| `.claude/story-memory/phase-section-part-chapter-area-specs/_index.md` | `dc08dea7b71ab239a8044577112b4aaebc2cac80` | `1–116` | direct (full) | complete | Invalidated in ch001 cache (`20149f50` -> `dc08dea7`); chain status verified |
| `.claude/story-memory/phase-section-part-chapter-area-specs/phase-1/section-1/section-1-spec.md` | `91120bacd61a0a843757616aa49d728d026ea307` | `1–84`, `143–232`, `301–380` | direct (routed) | complete | Not in ch001 cache; Header, Part 30 table, Section Arc, NP1/NP2, Threads, Arcs, Progression, Opposition, Knowledge/Reveals, Hand-off, Exclusions, Notes |
| `.claude/story-memory/phase-section-part-chapter-area-specs/phase-1/section-1/part-1/part-1-spec.md` | `b78fdf9efea7b47b237437d4fc1037deab0633ab` | `1–66`, `177–269` | direct (routed) | complete | Exceeds ch001 cache (`[12,26],[246,251]`); Header, Thematic Movement, Ch 001–003 entries, Threads, Arcs, Progression, Pressure, Cut Plan, Closing State, Exclusions |
| `.claude/story-memory/phase-section-part-chapter-area-specs/phase-1/section-1/part-1/chapter-002-spec.md` | `70eb2f5b900d1179e7dfa54fca8da4b7c50d3b91` | `1–740` | direct (full) | complete | Active Chapter Spec v1.2 (CONFIRMED 2026-12-23) |
| `.claude/story-memory/ledger-worlds-calendar/_index.md` | `e7cb602503c430d9c088f514994bdac8b3d657a6` | `1–245` | direct (full) | complete | Invalidated in ch001 cache (`d9585f98` -> `e7cb6025`); Current Position + baseline tables + Events Log |
| `.claude/skills/narration-novel-macro-story-law/SKILL.md` (Part 30) | `8eb326e0e9f1b8792960e784e455cba43c96eccd` | `1–886` | cache (full) | complete | ch001 seed (`2026-12-22-chapter-001-gate-1-seed.json`); covers Areas 1–2 (EOF) |
| `.claude/skills/narration-novel-book-structure-law/SKILL.md` (Part 2) | `fdc20da4cd300a5b2744becf55b845679a1dbd4a` | `1–1128`, `1178–1472` | cache (routed) | complete | ch001 seed; covers Areas 1–7, 9–10 (Area 8 is Post-Area Audit Indicator, not needed for drafting) |
| `.claude/skills/narration-novel-creative-flexibility-law/SKILL.md` (Part 28) | `5239d3b57055803b2fc31131ec3431e97d62a1b9` | `1–329`, `384–522`, `588–635`, `666–1009`, `1069–1712` | cache (routed) | complete | ch001 seed; covers Areas 1–4, 6–8, 10, 12–15, 17–20 (DCG, Naming, Depth Tests, Position Header) |
| `.claude/skills/narration-novel-thematic-law/SKILL.md` (Part 36) | `d65be58e86db92d2bb20bb2ada37fecdfb2c238f` | `1–219`, `324–492`, `567–1782` | cache (routed) | complete | ch001 seed; covers Areas 1–4, 7–12, 15–27 (Flow review, Vitality, Order of Introductions, Craft) |
| `.claude/skills/spec-story-specification-law/SKILL.md` (Part 38) | `aad442f7e201a88f8c3171d32cb50c47bb54f2f5` | `16–33`, `57–687`, `748–998` | cache (routed) | complete | ch001 seed; covers Areas 1–6, 9 (Spec chain, Scene Map, Level Table, Check #18) |
| `.claude/skills/worlds-calendar-law/SKILL.md` (Part 41) | `3ae378da2f07d862cb6407a10a5ca722fc3b8257` | `1–303`, `335–461` | cache (routed) | complete | ch001 seed; covers Areas 1–6, 8–10 (no festival falls on PD 1–3, so Area 7 N/A) |
| `.claude/skills/cultivation-power-and-lifespan-law/SKILL.md` (Part 3) | `450f042fd47ad5b47e5ee593a04924c4cf533e88` | `1–606`, `691–973`, `1329–1496`, `1569–1697`, `2010–2106` (cache); `2461–2577` (direct) | cache + direct (routed) | complete | ch001 seed covers Areas 1, 3, 7, 8, 12, 16; direct read covers Area 21 (Physical Capability Envelope & Sensing) |
| `.claude/skills/narration-dialogue-and-social-interaction-law/SKILL.md` (Part 29) | `fccf3ebc4673c7d9d5f36a37bc479cb2eb970ebc` | `1–581`, `584–609`, `628–1425`, `1476–1584` (cache); `1426–1480` (direct) | cache + direct (routed) | complete | ch001 seed covers Areas 1–6, 8, 10–17, 19 (Speech, Contractions, Pattern Rule, Rule 29.12.1.3 Visibility); direct read covers Area 18 (Cross-Language & Species Speech) |
| `.claude/skills/character-monster-law/SKILL.md` (Part 40) | `0382dd468ad84c61d8321a018b3f629969e8c9f4` | `31–80` | direct (routed) | complete | Area 1 (Area 1.2 / Rule 40.1.2.1: Bison/Minotaur is a person, not a monster; pigs are ordinary animals) |
| `.claude/skills/narration-content-density-law/SKILL.md` (Part 35) | `00280b0efa728d029c15d42b2debd8b2f867e3b5` | `1–249` | cache (routed) | complete | ch001 seed; CDL-2 baseline (report-only) |

---

## 2. Preconditions & Spec-Chain Status

- **Stop Condition 1 (Chain in force — Part 38 Rule 9.1.1):** **PASS.** Registry `_index.md` shows Section `1.1` `CONFIRMED` (v1.10), Novel-Part `1.1.1` `CONFIRMED` (v1.11), Chapter `1.1.1.001` `COMPLETED` (v1.3, `4/4 Areas`), Chapter `1.1.1.002` `CONFIRMED` (v1.2, `0/5 Areas`).
- **Stop Condition 2 (Whole-build completeness):** **PASS.** `Build mode: whole`, `Chapter pacing: Medium`, `Chapter size target (words): 15,000`, all 5 Area blocks carry Pacing, Size target (3,000), and Budget stretch (`up to 0.72 of target` with reason), and `### 5.0 — Scene Map` covers S4–S7 with join state at the Area 01–02 seam. Full review passed (`2026-12-23`, line 740) -> no review warning.
- **Stop Condition 3 & 5 (Disk state):** **PASS** (verified against `projects/novel-starward-saga/phase-1/section-1/part-1/`). Chapter 001 is written; no Chapter 002 file or Area files exist.

---

## 3. Canon Constraints the Draft Must Honour

### A. Structure, Markers & Separators (`create-chapter.md`, Part 2 Rule 6.3.4a, Part 38 Rule 2.4.12)
- **Whole build, 5 Area blocks in 4 scenes (`S4`–`S7`):**
  - `<!-- AREA 01 -->` (**S4**, Day 1, Slow): opens immediately after the Chapter's opening date line. **No `---` before Area 01.**
  - `<!-- AREA 02 -->` (**S4** continued, Day 1, Medium): **NO visible `---` break, NO second date line, NO time label, NO recap.** Hidden `<!-- AREA 02 -->` marker only; opens in motion from the exact join state (Hercules has shouldered the water and set off down the path; Bison moves down by the open ground apart from the path; something unsaid between them; light full on the well and forest wall; sun climbing; zero time elapsed).
  - `<!-- AREA 03 -->` (**S5**, Day 2, Medium): preceded by `---`, then the Day 2 date line directly after the break.
  - `<!-- AREA 04 -->` (**S6**, Day 2, Medium): preceded by `---`, **NO date line** (same day as S5). Opens *in medias res* (cart already sliding).
  - `<!-- AREA 05 -->` (**S7**, Day 3, Slow): preceded by `---`, then the Day 3 date line directly after the break.
- **No `⁂` time skips** are planned anywhere in Chapter 002.
- **No Area titles** appear in the staged `.md` or `.docx`.

### B. Word Bands (`create-chapter.md`, `guardrail-audit-gate-law.md`, Settled 2026-12-12)
- **Counting rule:** Words only; date lines, `<!-- AREA NN -->` markers, and `---` marks excluded.
- **Per Area block (all 5 Areas have target `3,000` and authorized `Budget stretch: up to 0.72 of target`):**
  - Floor (55%): **1,650 words** (going below blocks).
  - Baseline (55%–60%): **1,650–1,800 words**.
  - Hard cap (72%): **2,160 words** (going above blocks at Gate 1 and `chapter_builder.py` refuses; aim a little under 2,160).
- **Chapter total (`T = 15,000`):** **8,250 to 10,800 words** (`0.55 T` to `0.72 T`).
- **Scene budgets (informational sums):** S4 = 6,000 (cap 4,320); S5 = 3,000 (cap 2,160); S6 = 3,000 (cap 2,160); S7 = 3,000 (cap 2,160).
- **Pacing:** Chapter Medium; Areas Slow / Medium / Medium / Medium / Slow. Pace by cutting other material, never by trimming speech to fit size.

### C. Calendar & Date Lines (Part 41 Areas 2–6, `ledger-worlds-calendar/_index.md`)
- **Live Current Position:** Story clock `Year 1247, Ilovany, Orvil, Day 1` (`1.1.1.001`, `1247.1.1 / PD 1`), Ilovany Day 1 weekday = `Orvil`.
- **Exact date lines (wholly italic, `Kind: present`, weekday verified by `((N + 1) mod 7) + 1`):**
  1. Top of Chapter (S4, Areas 01–02, PD 1): `*Year 1247, Ilovany, Orvil, Day 1*`
  2. Start of S5 (Area 03, PD 2, after `---`): `*Year 1247, Ilovany, Nuvil, Day 2*`
  3. Start of S7 (Area 05, PD 3, after `---`): `*Year 1247, Ilovany, Yevil, Day 3*`
- **Same-day step back (Area 01):** Steps back inside Day 1 from Ch 001 Area 04 (hours after sunrise) to first light at the village — lawful planned `cut to another thread` (Part 41 Rule 41.6.1.2); shown by light/frost/place, not by a time label or date change.
- **Season & Ages:** Season is Spring (word `"spring"` lowercase, at most once in Area 01; village season names are Spring/Summer/Autumn/Winter). Hercules is **28** (born 1218), Bison is **27** (born 1219). No festival falls on PD 1–3.

### D. POV, Speech & Plain Language (Part 2, Part 29, Part 36, `guardrail-plain-language.md`)
- **POV:** Single Deep POV — **Hercules** across all 5 Areas (`Dual-POV Area: no`). No narration of Bison's private thoughts or what the wind tells him (Area 05).
- **Formatting & Speech:**
  - Dialogue format: `*"..."*` (named item inside speech in roman is the one lawful break).
  - **No em-dashes** anywhere (Check #3).
  - **No contractions in narration** (Check #4 FAIL); **speech may contract** by speaker habit, and fragments/natural variation are allowed (Canon Amendment 2026-12-15).
  - **Dialogue Pattern Rule (Check #4):** `< 3` instances per Area block of any single fault (`DF-1` sameness, `DF-2` briefing speech, `DF-3` traded one-liners, `DF-4` unanswered line).
  - **Plain Language & Directness (Check #22):** Everyday words, no modern slang (`22-3`), no flattening (`22-6`), one-clause plain explanation at first use of any special term (`22-8`, including qi in Area 01), no double meaning (`22-9`, narration only), no jargon wall (`22-10`), no unclear figure (`22-11`, narration only), Directness (`22-D`, narration only — `< 3` faults per Area block).
  - **Address forms (Settled 2026-12-23):** Bare first names or unstated direct address; **do NOT use "Carter" or "Miller" as calls** (trades are descriptions only). Jowan blaming Neot by name to the lane (not to his face) stays approved.
  - **Species speech (Part 29 Area 18):** No Minotaur species term, no old-tongue word coined or spoken in Chapter 002.

### E. Cultivation Visibility, Level-Once & Part 3 Physical Baseline (Part 3 Areas 1, 3, 21; Part 29 Rule 29.12.1.3; `guardrail-level-once.md`; Settled 2026-12-23)
- **Hero ranks (Area 01 only):** Show Hercules's and Bison's effective rank ***Champion Level 8 High*** (bold-italic) **once** each in Area 01, with an unnamed push beneath held down by a weight. **True rank (`Xiantian Realm — Demigod Level 1 Mid`) stays completely unstated and unnumbered** (author waiver of Rule 29.12.1.3 dual-level clause for Ch 002). **Never restate or re-hint either hero's rank in Areas 02–05.**
- **Villager first readings (once each, never repeated):**
  - Area 01: Lowen Wray (`Unawakened`, absence of qi; explain qi in one plain clause).
  - Area 02: Pasco Cobb (`Unawakened`), Kitto Hale (`Unawakened`), Talan Yeo (`Unawakened` — **only if he appears**).
  - Area 03: Senara Polglase, Jowan Angove, Neot Hosken, Cador Roskilly (all `Unawakened`; do **not** repeat Neot in Area 04).
  - Area 04: Ebrel Tangye (`Unawakened`), **Enyd Carrow (`***Senior Level 1 Low***` — one clear in-scene identification)**, Newlyn Pengelly (`Unawakened`).
  - Area 05: **Uthno Nancarrow (`***Senior Level 1 Low***`)**, Alun Tredinnick (`Unawakened`).
- **Part 3 Area 21 physical & sensory grounding:** Champion passive baseline is 20×+ Unawakened strike force, 25–40× speed, and passive qi sensing detects realm tier at 30 m with accurate qi level reading (grounding Hercules's sensing of villagers and his restrained "three leans" on the cart in Area 04). Neither man senses or reads Skyvein Forest. No villager cultivates or practises; no Named Move is shown.

### F. Part 30 Locks, Standing Exclusions & Chapter Rails
- **P30-L8 Forbidden Entities:** Zero mention or allusion to Three Moon Sects, Dragon Mountain, or Empire of Gods.
- **P30-L9 Sentient Monsters & Part 40:** Zero sentient monsters or allusions. Bison and the Minotaur species are persons (Part 40 Area 1.2 / Rule 40.1.2.1); pigs in Area 05 are ordinary animals (Rule 40.1.1.2). No monster appears in Ch 002.
- **P30-L5 Crisis Density:** `none` (no combat, political crisis, breakthrough, or major revelation).
- **Author-removed concepts:** Zero Sapphire Line wording (no hum, frequency, vibration, resonance, relay, bedrock, pulse, or sound on sap-lines).
- **Secret / Hero rails:** No `"Olympus"`, `"the Seal"`, `"Demigod"`, banishment, charges, father/uncle names, old-tongue words, Named Moves, or Minotaur species terms/horns/tail/bull head/transformation. Bison has a man's face in a long coat; one small unexplained care per Area (01: well's still water; 02: coat closed in warming sun; 03: work gloves kept on; 04: no new care, coat/gloves hold; 05: ditch's standing water + high ground).
- **Forest & Trees (Area 05):** Forest seen from outside only, never entered, never sensed. Plant three red posts, *Thornweft* curtain, and plank at hedge gap (meanings/owner unstated). *Thornweft* + up to 2 other trees from the author's 15 in **plain italics** (never bold-italic); **never** *Eldergrain*, *Mistcrown*, *Deepdrinker*, or *Sapphire Larch*.
- **Place naming guard:** Grist mill and mill yard stay descriptors; **never** call the grist mill bare `"the mill"`. Sawmill is `Longsaw Mill`. Meeting hall and shrine stay descriptors.
- **Collective code (Part 39 Rule 39.23.1.5):** Village carries no code by author ruling (`2026-10-06`); not a blocking item.
- **Section 1 / Part 1 mandates served:** World Introduction (met in use, never a tour), Ensemble Introduction (Hercules & Bison, each wanting something), Hercules & Bison's Daily World (long first sequence), One Sky (weather/light/shared days/work, no tree link to Ch 001), plants for Row 2 (Seal as daily weather), Row 12 (two strong protectors), Row 3 (cause of their own, lightly), and The Promise (one flat procedural question put once to the lane in Area 04).

---

## 4. Conflicts, Possible FAILs & Check #21 Assessment

### Spec Conflicts
- **None.** Chapter Spec 1.1.1.002 v1.2 is fully aligned with Part 30, Section Spec 1.1, Novel-Part Spec 1.1.1, Part 41, and `ledger-worlds-calendar/_index.md`. All earlier parent variances (PD 1–3 window, closing beat, One Sky carried in, Tier D naming timing, Bison's look) are already settled and logged.
- **Minor non-blocking registry bookkeeping drift (from Ch 001 Gate 2):** `.claude/story-memory/phase-section-part-chapter-area-specs/_index.md` lines 94 and 100 still show `0/29 Chapters` (Section 1.1) and `0/9 Chapters` (Novel-Part 1.1.1) despite `1.1.1.001` being `COMPLETED`. Does not fail Stop Condition 1 or Check #18(a); Chapter 002's Gate 2 completion pass should refresh both cells to `2/29` and `2/9`.

### Possible Gate 1 FAIL Watchlist (for Drafting & Editing)
1. **Word-band cap (Check #10 / `measure`):** Every Area uses the 0.72 stretch (`2,160` cap, `1,650` floor; total `8,250–10,800`). Exceeding `2,160` in any Area block blocks at Gate 1 and `chapter_builder.py`.
2. **Level-Once (Check #8 element 8-V):** Watch against re-hinting Hercules's or Bison's rank in Areas 02–05, repeating Neot Hosken's reading in Area 04, omitting Talan Yeo's reading if he appears, or omitting the one-clause plain explanation of qi at Lowen Wray's reading in Area 01.
3. **Address forms (Settled 2026-12-23):** Do not slip into `"Carter"` or `"Miller"` as vocative calls.
4. **Grist mill descriptor:** Do not write bare `"the mill"` for the grist mill.
5. **Tree formatting & exclusions (Area 05):** Plain italics only (never bold-italic); never use *Eldergrain*, *Mistcrown*, *Deepdrinker*, or *Sapphire Larch*.
6. **Directness (22-D) & Dialogue Pattern Rule (Check #4):** `< 3` instances of any single fault per Area block; zero narration contractions; zero em-dashes.
7. **Area 01–02 seam (Check #16 16-J):** Zero visible break, zero date line, zero recap, zero time gap between Area 01 and Area 02.

### Step 0 DCG & Check #21 Questions
- **Step 0 DCG:** No open or deferred branch remains to ask before drafting; all prior deferrals (Tier D names, address forms, Level Table, Area 05 plants, village code, Bison's first move) are settled in v1.2.
- **Check #21:** No pre-draft Check #21 question is triggered. Carried `[DEFER]` items (`hercules` element 7 drop-depth; `bison` element 7/ON half, menu item 4 question habit, drift rows 1/2/6; unwatched-hour candidate already closed by `bison` Evolution Entry 12) remain **information-only** at Gate 1 unless the draft itself introduces a new profile departure or voice break (16-G).
- **Tier D escalation guard:** Neot Hosken (Area 03 spot/point/credit), Newlyn Pengelly (Area 04 axle check/finding/credit), and Lowen Wray (Area 01 request) are explicitly authorized at Tier D. Only a *new* unapproved consequential act by a Tier D villager in prose would trigger a Gate 1 keep-vs-promote question (Options: Keep Tier D for this one act / Promote to Tier C and redraft after `/character-behavior`; Recommendation if triggered: revise the beat so the villager stays within authorized Tier D scope).

---
last_used: 2026-12-23
---
# Chapter 1.1.1.002 (*The Well at First Light*) — Lane (a) Grounding Read Report

**Repo:** `jpdash-creator/saga-repo` at `main` `6a5b6758bbc885776d5aad3585ada0d53bacaf43` (read-only; no repo writes made).
**Graph lookups:** `canon-graph/lookup/names.tsv` (Hercules, Bison, Minotaur, 13 Tier D villagers, 6 off-page heroes), `parts.tsv` (Part 29, Part 39), `rules.tsv` (29.12.1.3, 39.23.1.5), `checks.tsv` (Check 21), `files.tsv` (hercules, bison, minotaur, `_tier-d`, Part 29 & Part 39 skills).

---

## 1. Verified-Read & Direct-Read Coverage Table

All HEAD and on-disk blob SHAs verified via `git rev-parse HEAD:<path>` and `git hash-object --no-filters -- <path>` (all match; clean worktree). Cache reuse is strictly limited to `2026-12-22-chapter-001-gate-1-seed.json` records with exact path + blob SHA match and full coverage of the required rules.

| Path | Git Blob SHA (12) | Exact Inclusive Line Ranges | Coverage | Completion |
|---|---|---|---|---|
| `AGENTS.md` | `14c59069da20` | `1-28` | direct | complete |
| `.claude/commands/create-chapter.md` | `e18676c32460` | `1-237` (of 464; preconditions, Step 0, Rule 39.23.1.5, drafting/editing) | direct | partial (routed) |
| `.claude/guardrails/audit/guardrail-forced-read-discipline.md` | `fe0d6b1efb6b` | `1-217` | direct | complete |
| `.claude/guardrails/quality/guardrail-behavioral-authenticity.md` | `a5338a66c40b` | `1-176` | direct | complete |
| `.claude/guardrails/quality/guardrail-level-once.md` | `93ee92e2e64e` | `1-29` | direct | complete |
| `.claude/story-memory/phase-section-part-chapter-area-specs/phase-1/section-1/part-1/chapter-002-spec.md` | `70eb2f5b900d` | `1-740` | direct | complete |
| `.claude/story-memory/ledger-character-hero/_index.md` | `7bf05a56e76d` | `1-196` | direct | complete |
| `.claude/story-memory/ledger-character-hero/hercules.md` | `42f96455840c` | `1-135`, `311-444`, `621-721`, `931-1086`, `1130-1220` (of 1220; §§1, 5-7, 11.1-11.4a, 11.7, 12-14) | direct | partial (routed) |
| `.claude/story-memory/ledger-character-hero/bison.md` | `baee4c105bba` | `1-72`, `1100-1179`, `1220-1324` (of 1324; §1, 11.3-11.4a, 11.6-11.7, 12-14) | direct | partial (routed) |
| `.claude/story-memory/ledger-people-society-civilization/minotaur.md` | `f2b37f181f4d` | `1-230` | direct | complete |
| `.claude/story-memory/ledger-character-side/_tier-d.md` | `52c2581f7b32` | `1-48` (header + all 13 Ch002 villager rows, lines `29-41`, + Ch001 rows `24-28`) | direct | partial (routed rows) |
| `.claude/skills/narration-dialogue-and-social-interaction-law/SKILL.md` | `fccf3ebc4673` | `1-581`, `584-609`, `628-1425`, `1476-1584` (covers Rules 29.4.4.7, 29.12.1.3, Area 16) | cache (`2026-12-22-chapter-001-gate-1-seed.json`) | complete (routed) |
| `.claude/skills/character-behavioral-synthesis-law/SKILL.md` | `9b68a2c20a86` | `1-884`, `1339-1504`, `1811-2146`, `2499-2908`, `3061-3650`, `4001-4200`, `4981-5114`, `5238-5379`, `5594-5677`, `5690-6241`, `6297-6408` (covers Rule 39.23.1.5 at L3217, Area 41.4, Area 44 Check #21 at L6160) | cache (`2026-12-22-chapter-001-gate-1-seed.json`) | complete (routed) |

---

## 2. Canon Constraints for Chapter 002 Draft (Per Person)

### A. Hercules (`hercules.md` — Viewpoint, Areas 01–05)
- **Identity & Level:** Age 28, human, village labourer cover. Effective rank `***Champion Level 8 High***` shown **once** in Area 01 only (own assessment); true rank (`Demigod Level 1 Mid`) never named or numbered. No rank restatement or hint in Areas 02–05.
- **Concealment & P30-L8 Rails:** Never name or allude to Olympus, Empire of Gods, the Seal by name, Zeus, Nandi, banishment, charges, death, home, or any old word. No Named Move. The Seal is felt only as late cold (Area 01), heat/weight/ceiling managed by breath and heavy honest work (Area 02), and internal binding holding pressure (Area 04) — no place on the body, no maker.
- **Voice (Traits with Range, 2026-12-15 Entry 13 + Entry 3):** Big, mild labourer; speaks from effort and obligation; asks freely in daily village talk and work (Entry 3), turns longer than wary short default, contracts as the village does (full words when standing between someone and harm or giving his word). Seldom hedged, coins no epigrams, no realm words/titles. Greets people by what they carry. Optional dry tease/exchange with Bison (Entries 1–2).
- **Area 04 Flat Question (The Promise):** One finished procedural question put once to the whole lane about the axle, with no follow-up; lets silence work (`B39-L08-POWERLESS-99`, `B39-L10-SILENCE-99`). Never put the ledger's motto ("standing is the argument") into dialogue or narration.
- **Planned Behavioral Signatures (31 total across both heroes; max 2 per hero per anchor, N39-3):**
  - Area 01: `L02-LEAD-99` + `L02-FIRST-99`, `L04-WEATHER-99` + `L01-HANDS-99`, `L14-PHYSICAL` (checks Bison), `L10-FILLER-99`, `L10-TURN-99`.
  - Area 02: `L21-STREET-99` + `L21-CROWD-99`, `L11-RECV-99` + `L05-FOOD-99`, `L04-CHRONIC-99` + `L24-PLATEAU-99` (CP-3 planted).
  - Area 03: `L01-OBJ-99` (copied hold, not "grip"), `L06-INFO-99` + `L29-WATCH-99` (CP-2 planted).
  - Area 04: `L08-REFLEX-99` + `L25-ESCAL-99` (audited steps on a load, no fight), `L03-UNFAKE-99` + `L13-CONFLICT-99`, `L08-POWERLESS-99` + `L10-SILENCE-99` (`L29-WAIT-99`), `L09-TELL-99` + `L36-COST-99` (CP-1 + first payment of `L36-COST-99`).
  - Area 05: `L01-GAIT-99` + `L13-GROUP-99`, `L29-WATCH-99`, `L14-PHYSICAL`, `L03-CHANNEL-99`.
- **Forest Guard:** Never turn `L02-DEFORM-99` or `L24-SENSE-99` toward Skyvein Forest or its sap-lines.

### B. Bison (`bison.md`, `minotaur.md` — On-Page, Areas 01–05)
- **Identity, Cover & Level:** Age 27, Minotaur (species-civilization person, never a monster). Effective rank `***Champion Level 8 High***` sensed **once** by Hercules in Area 01 only; true rank (`Demigod Level 1 Mid`) unstated; no repeat in Areas 02–05.
- **Public Look & Small Cares (Settled 2026-10-07):** In public he has a **man's face**; villagers see a very large man in a long coat buttoned to the collar, never startled. **Zero** horns, tail, bull head, transformation, species word, or startled old-tongue oath anywhere in Chapter 002. Horn/tail Layer lines (`L33-FIRST-99` horn half, `L03-LEAK-99`, `L01-ENTRY-99`, `L01-PROX-99`, `L09-TELL-08`) stay unrendered. `minotaur.md` §4.4 depth rule is satisfied in Section 1 solely by the hidden cares:
  - Area 01: keeps well back from the Hedge Well's mouth and still water (Entry 1).
  - Area 02: long coat stays shut to the throat in warming sun while sleeves go up (Entry 2).
  - Area 03: hands stay covered in plain work gloves even for fine repair (Entry 5).
  - Area 04: no new care; scramble tests coat and gloves and they hold.
  - Area 05: keeps well back from ditch's standing water; stands on high ground in moving air.
  - Never explained by Hercules, narration, or dialogue.
- **Voice (Traits with Range, 2026-12-15 Entry 13 + Entry 4):** Plain village words in exact order; asks freely in daily village talk/work (Entry 4); contracts as the village does (full words for steps that must not be mistaken); no hedging, no epigrams, uses no one's name / no vocative (`B39-L10-NAME-05`). Hands answers/credit over in Areas 03 and 04 (`L13-MASK-99`, `L27-WIN-01`). Optional dry remark in company (Entry 3). No Named Move, no invented/ahead-of-world tech (`L24-TECH-99` and CP-3 not rendered).
- **Planned Behavioral Signatures:**
  - Area 01: `L32-SOCIAL-99`, `L05-RITUAL-04` (waits for Hercules), `L19-PLACE-99` + `L13-LOYAL-01`, `L10-FILLER-04` + `L10-NAME-05`.
  - Area 02: `L19-PLACE-99`, `L23-DRESS-99`, `L13-LOYAL-01` + `L02-RANGE-06`.
  - Area 03: `L23-OFFDUTY-99` + `L23-DRESS-99` (CP-1 + giveaway half of `L36-COST-99`), `L13-MASK-99` + `L27-WIN-01`.
  - Area 04: `L21-PANIC-04` + `L27-POWERLESS-01`, `L36-SUBOPT-99` (wrong-problem error at wheel), `L13-MASK-99` + `L27-WIN-01`.
  - Area 05: `L32-SOCIAL-99`, `L19-PLACE-99` + `L02-LEAD-09` (what the wind tells him is off-page context, not narrated by Hercules).

### C. Tier D Villagers (13 Rows in `ledger-character-side/_tier-d.md`, lines 29–41)
All 13 rows already exist (`Not yet established`). Speaker caps: S4 (Areas 01–02) max 4; Area 03 max 3; Area 04 max 3; Area 05 max 2. Unnamed villagers are texture and do not speak. Address rule (settled 2026-12-23): bare first names or unstated; **no "Carter" or "Miller" calls** (trades are descriptions only). No villager practises cultivation.

| Person | Area(s) | Role & Speaking Status | Level (Mention Once) | Key Constraints / Settled Rulings |
|---|---|---|---|---|
| **Lowen Wray** | 01, 02 | Baker's helper (required speaker) | Unawakened (Area 01; explain qi in 1 clause) | Brings Area 01 request for heavy end at crossing; jokes about Hercules's table in Area 02. Tier D retained (settled). |
| **Pasco Cobb** | 02 | Toll collector at Alder Bridge (required speaker) | Unawakened (Area 02) | Works bar, counts loads. |
| **Kitto Hale** | 02 | Cooper (required speaker) | Unawakened (Area 02) | Asks for heavy end of full cask (pays Area 01 request). |
| **Talan Yeo** | 02 | Rowantree Inn stable helper (optional speaker) | Unawakened (Area 02, only if used) | Conditional reading settled. |
| **Jowan Angove** | 03, 04 | Carter (required speaker) | Unawakened (Area 03; do not repeat in 04) | Lashes load in 03; blames Neot by name to the lane (not to his face) in 04 (approved). |
| **Neot Hosken** | 03, 04 | Carter's lad (**silent** in both Areas) | Unawakened (Area 03; do not repeat in 04) | **Settled Tier D exception:** spots jam & points to it in 03, receives credit; blamed in 04; never speaks, never diagnoses/mends. |
| **Senara Polglase** | 03 | Sack-weigher (required speaker) | Unawakened (Area 03) | Mill yard tally/weighing. |
| **Cador Roskilly** | 03 | Grist-mill miller (required speaker) | Unawakened (Area 03) | Explains crane to Bison. (Grist mill never called bare "the mill".) |
| **Enyd Carrow** | 04 | Lane villager / basket-weaver (required speaker) | `***Senior Level 1 Low***` (Area 04) | **Settled cue:** mentions the hall will want to hear it (no summons/referral); Hercules senses faint trace and identifies `***Senior Level 1 Low***` once. |
| **Newlyn Pengelly** | 04 | Wheelwright (required speaker) | Unawakened (Area 04) | **Settled Tier D exception:** examines worn axle part Bison leaves visible, clears Neot, receives credit; stays Tier D for this one finding. |
| **Ebrel Tangye** | 04 | Child in cart's way (**silent**) | Unawakened (Area 04) | In danger only, nobody hurt; small fast heart, no qi. |
| **Alun Tredinnick** | 05 | Farmer (required speaker, 1 line) | Unawakened (Area 05) | Sows strip against hedge. |
| **Uthno Nancarrow** | 05 | Forester (required speaker, 2 sentences in 1 turn) | `***Senior Level 1 Low***` (Area 05) | Faint trace of qi; quiet boots are craft; nobody practises. |

### D. Off-Page Named Persons in Spec
- **Varys, Valia, Varya, Aeries, Aalia, Aegon:** Off-page, unchanged from Chapter 001; zero cross-knowledge between capital and village lines; no mention in prose.
- **Chapter 001 Tier D names (Ivo Lathram, Nessa Pryor, Garth Maddock, Ruan Fenner, Orla Maddock) & unnamed Ch001 Area 04 farmer:** Must not be reused or appear.

### E. Part 29 & Part 39 Rules (incl. Rule 39.23.1.5)
- **Rule 39.23.1.5 (Collective Behavior Codes):** Greenhollow Cross carries **no code** by author ruling (2026-10-06) — not blocking. No code binds Hercules (guest). Minotaur species code (`minotaur.md` lines 158–182) binds Bison inwardly/invisibly.
- **Demonstrated, Never Named (N39-2 / Check #20 element 20-9):** Never state a registered trait as a property in narration.
- **No Triple-Dimension Beats (N39-3):** Max 2 registered dimensions per character per anchor.

---

## 3. Spec Conflicts, Possible FAIL Risks & Check #21 Exposure

### Spec Conflicts
- **None.** All settled author rulings in v1.2 align cleanly with `hercules.md`, `bison.md`, `minotaur.md`, `_tier-d.md`, Part 29, and Part 39.

### Possible FAIL Risks to Guard During Drafting
1. **Stale `_tier-d.md` descriptors:** Existing rows hold older build details (e.g., Lowen's mug of barley water, Cador's "will do for a day", Enyd's willow rod). Per v1.1 Settled notes, kept rows preserve name/kind/parent/code and Gate 2 rewrites descriptive cells from the new draft — do not let stale descriptors override spec beats or force unnatural prose.
2. **Level-Once & True-Rank Rail (Check #8, 8-V):** Any repeat of Hercules's/Bison's effective rank after Area 01, any mention/hint of `Demigod`, or any repeat of Neot's/Jowan's/Lowen's first reading is a Major FAIL or repetition finding.
3. **Bison Cover / P30-L8 / Concealment:** Any horn, tail, bull head, species word, old-tongue word, "Olympus", "Seal" by name, or Named Move is a blocking FAIL.
4. **Tier D Consequential-Act Boundary:** Beyond the settled Neot, Newlyn, and Lowen rulings, any new consequential act by a Tier D villager (e.g., a blow, a formal charge laid at the hall) triggers a blocking author flag.

### Check #21 Exposure (Options + Recommendation)
- **Carried `[DEFER]` items** (ruled `[DEFER]` 2026-10-07 / 2026-10-17; listed as information only at Gate 1):
  - **Hercules:** Section 1 Element 7 drop-depth proposal (`[DERIVED]`, flagged).
  - **Bison:** Section 1 Element 7 drop-depth proposal & ON-half vs plain-word habit; menu item 4 (question habit); Section 11.6 Drift Map rows 1 (first kill), 2 (first defeat), 6 (loss of Hercules). *(Unwatched-hour candidate is CLOSED by Evolution Entry 12.)*
- **Options:**
  - **Option A (Recommended):** Keep all carried `[DEFER]` items as `[DEFER]` (information only at Gate 1) and ask nothing at Step 0. None is triggered by Chapter 002 (no combat kill/defeat/loss, no technical-register drop-depth dispute), and Evolution Entries 1–4 & 13 already govern Chapter 002 speech and cares.
  - **Option B:** Surface the carried `[DEFER]` items to the author at Step 0 for formal closure before drafting (adds unnecessary author friction on beats not in Chapter 002).
- **Gate 2 Bookkeeping Note:** Section 14 Evolution Entries 1–3 (`hercules.md`) and 1–5 (`bison.md`) already stand with `Area Ref: not yet shown`; Gate 2 fills `1.1.1.002` and appends none unless a new Check #21 evolution arises in the draft.

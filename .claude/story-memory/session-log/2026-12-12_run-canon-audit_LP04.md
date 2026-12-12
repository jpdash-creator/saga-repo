# /run-canon-audit 2026-12-12, instance LP04 log

- Instance: LP04
- Lane: ALCA Mode B (spec instance, protocol section E)
- Category: 7 (Ledgers and specs)
- Date: 2026-12-12
- Mode: read-only; this log is the only file written.
- File group (under `.claude/story-memory/phase-section-part-chapter-area-specs/phase-1/section-1/part-1/`):
  - `chapter-002-spec.md` (ref 1.1.1.002; registry: CONFIRMED, v1.1, 0/5 Areas)
  - `chapter-008-spec.md` (ref 1.1.1.008; registry: CONFIRMED, v1.0, 0/6 Areas)
- Parent: `part-1-spec.md` (same folder), targeted Grep for each Chapter's entry.

## Progress

Reads done before the group files (protocol rule 2): `guardrails/_index.md`; `guardrails/audit/guardrail-canon-scorecard.md`;
`guardrails/audit/guardrail-alca.md`; `guardrails/ledger/guardrail-story-spec-law.md` (in full);
`guardrails/authority/guardrail-prohibited-creative-acts.md`; `commands/clean-slate.md`; `guardrails/quality/guardrail-level-once.md`;
the registry `story-memory/phase-section-part-chapter-area-specs/_index.md` (in full). Part 38
(`skills/spec-story-specification-law/SKILL.md`) read only at lines 176-190 and 428-432 (the Level Table and Rule 2.4.13), and by Grep.

Targeted verification reads outside the group (cross-reference only, nothing audited there): `part-1-spec.md` lines 1-80 and
Grep of the Chapter 002 and 008 entries; `chapter-001-spec.md` (Scene Map ids, "farmer"); `ledger-character-side/_index.md`
lines 200-223, 268-275, 300-327; `ledger-character-hero/hercules.md` lines 1120-1190; `bison.md` lines 1210-1235, 1266;
`ledger-worlds-calendar/_index.md` lines 1-64, 160-239; `ledger-worlds-location/_index.md` (Grep); `skills/worlds-calendar-law/SKILL.md` (Grep).

---

## FILE 1: chapter-002-spec.md (710 lines; ref 1.1.1.002)

### Checks that passed (evidence)
- Header: Spec Status CONFIRMED; Spec Version v1.1; Last Updated 2026-12-12; `Last Sync: none`; built-against stamp `story start`
  (lines 4-8). Registry row (`_index.md:104`): CONFIRMED, v1.1, 2026-12-12, 0/5 Areas: agrees with header and with the 5 Area blocks.
- All five `**Area status:**` lines read PLANNED (lines 128, 204, 278, 350, 425). Build mode `whole`; size targets 2,000, 1,600, 1,800,
  2,000, 1,600 = 9,000 = the Chapter size target; the Budget stretch ceilings 1,440 + 1,152 + 1,296 + 1,440 + 1,152 = 6,480 = 0.72 x 9,000;
  Scene Map S4 to S7 budgets 3,600 + 1,800 + 2,000 + 1,600 = 9,000; scene numbers continue Chapter 001's S1 to S3 (checked in
  `chapter-001-spec.md:91-93`). The Behavioral Plan tables hold 8 + 6 + 4 + 7 + 6 = 31 rows, which agrees with the 2026-12-12 Audit note
  (line 710: 50 less 19 = 31), and none of the 19 removed codes is present in its Area.
- No inline `[SETTLED]`, `[OPEN]`, `[ASKED]`, `[SKIPPED]`, `[FROM]` or provenance tag anywhere (Grep, both files). One final section
  `## 7 — Audit and Settlement Notes` stands last; `## 6 — Completion Record` reads "not yet written".
- Forbidden realm vocabulary (AL-6): Grep of all ten terms over both files, 0 hits.
- Chain: Chapter 002 entry of `part-1-spec.md` (lines 49-62) agrees on name, purpose, window (Year 1247, Ilovany, Day 1 to Day 3), opening hook,
  closing beat ("The forest at the edge of sight."), pacing Medium, word budget 9,000, Area outline (four steps) and setup keys. The Bison
  line the entry carries ("a very large man in a long coat, with a man's face") is the amended one the Variance note at line 674 asks for.
- Calendar: Phase Day 1 is `Year 1247, Ilovany, Orvil, Day 1` and the weekday list is Sanvil, Mavil, Orvil, Nuvil, Yevil, Mirovil, Alovil
  (`worlds-calendar-law` lines 77, 138); Day 2 Nuvil and Day 3 Yevil are right; Ilovany has 28 days; the window nests inside Section 1.1's planned
  window (`ledger-worlds-calendar/_index.md:174`). Ages 28 and 27 agree with `hercules.md:17` and `bison.md:17`.
- AL-5: every person, place and register the spec uses exists or is marked new. Hero files `hercules`, `bison`; species `minotaur`
  (`ledger-people-society-civilization/minotaur.md`); `azure-sky-kingdom-state` (`ledger-people-society-faction/`); place files
  `azure-sky-kingdom`, `nine-suns-continent`, `greenhollow-cross`, `skyvein-forest`; four pointer rows (Hedge Well, Alder Bridge, Longsaw Mill,
  Rowantree Inn) at `ledger-worlds-location/_index.md:83-86`; `ledger-worlds-travel/alder-bridge.md`; 13 Tier D rows (Lowen Wray, Pasco Cobb,
  Kitto Hale, Talan Yeo and the nine Step 0 names) at `ledger-character-side/_index.md:206-218`, with Enyd Carrow and Uthno Nancarrow carrying
  `RLM-SENIOR-1-LOW[ASKED]` and `CC-S2[ASKED]` as the spec's line 702 says. All 29 Hercules codes and 25 Bison codes the Behavioral Plan and
  notes cite are present in `hercules.md` and `bison.md` (Grep -o). The 15 trees are marked new (each enters `ledger-named-items` at Gate 2).
- Realm words Champion, Senior, Unawakened are Part 3 terms (`cultivation-power-and-lifespan-law` lines 34-39, 126). No fight in any Area, so no
  Engagement Ledger or Situation line is owed.

### Findings

**LP04-F01 | Major | cat 7 | chapter-002-spec.md:657 (also :682, :693; :168 and :548 for the arc cells)**
- Quote: "Each hero gets a new Evolution Entry in Section 14 of the hero file ... written at the one Gate 2" (line 657).
- The spec orders new Evolution Entries at the one Gate 2 for three rulings (the speech `[EVOLVE]` for Hercules and for Bison, and Bison's work
  gloves, lines 657, 682, 693), and "fixes no entry number". The hero ledgers already hold all three, kept by the scrub as author rulings with Area Ref
  `not yet shown`: `hercules.md:1174` (Entry 3, the speech ruling of 2026-10-07), `bison.md:1265` (Entry 4, the speech ruling) and
  `bison.md:1266` (Entry 5, the gloves as "a third form of the same care"). Section 14 is append-only, so a Gate 2 that follows the spec writes duplicates
  the ledger cannot remove (a correction is a new entry), and the spec says nothing of what Gate 2 does with the existing `not yet shown` cells.
  The same stale "carried to the hero's ledger field at Gate 2" holds for the eight arc text cells (Stated Want, Underlying Need, Deepest Fear, Belief; lines 577-586):
  `hercules.md:498-501` and `bison.md:601-604` already carry them `[ASKED]` (idempotent, harmless; the two arc-vector cells were not checked).
- Why Major and not Minor: an append-only write that a reader of the spec would make. Lower reading: a Gate 2 instance that reads Section 14 first
  (ledger supersedes spec) would not duplicate. STRUCTURAL: no (a words fix in the spec's notes; the author decides it).

**LP04-F02 | Minor | cat 7 | chapter-002-spec.md:655 (also :168, :244, :251, :600, :653, :656-657, :682, :694, :703; and chapter-008-spec.md:464, :699, :761, see FILE 2)**
- Quote: "are marked `pending redraft` and rewritten from the redraft at the one Gate 2" (line 655).
- One root cause: notes written for the earlier redraft build state ledger facts the scrub has since changed. (a) Rows and Section 7 address cells "marked
  `pending redraft`": Grep finds 0 hits in `ledger-character-side`, `ledger-worlds-location` and `ledger-character-hero`; there is no redraft any longer.
  (b) "the `[DEFER]` rows in Section 12 of each hero file ... stay in the ledger" (line 656) and "The Check #21 Deferred rows (row 1 in Section 12 of each hero file) stay open" (line 657): the Deferred
  tables of all eight hero files are empty to the header (`hercules.md:1132-1133`, `bison.md:1222-1223`, `aalia.md:1053-1054`, `aegon.md:1149-1150`, `aeries.md:1011-1012`,
  `valia.md:1143-1144`, `varya.md:1048-1049`, `varys.md:1112-1113`), as `clean-slate.md` Scrub rules require, so the pointer lands on nothing; the deferrals survive only in the
  spec's own notes (lines 694, 703). (c) The Open note at line 600 says the Aegon row "reads the Azure Sky Palace"; the row
  reads `OPEN-AREA — current prose location not yet established` (`ledger-worlds-location/_index.md:137`). (d) "written again if it rolls back" (line 244) for
  `ledger-worlds-travel`: the file `alder-bridge.md` stands. Steers little (the Gate 2 rewrite of those cells is still right), hence Minor. STRUCTURAL: no.

**LP04-F03 | Minor | cat 7 | chapter-002-spec.md:101 (5.0a header row; the header block lines 41-52 carry no Level Table)**
- Quote: "| Area | Person (tier) | Level | How the reader learns it | Cross-level moment |" (line 101); plan lines re-hinting a shown level: "the Champion in him could have set the cask on the cart with one hand" (line 109).
- Part 38 Rule 2.4.13 and the Level Table template (`spec-story-specification-law` lines 184-188, 430-432) and `guardrail-level-once.md` lines 19-20 put a Level
  Table with a **Mention** column and a **level last shown in** column in the Chapter Header Block, asked of the author per named person at creation and
  revision. This spec was confirmed before the Level-Once amendment (2026-10-31) and has only the 5.0a Cultivation Visibility table. 5.0a plans the Champion
  rank of Hercules and Bison to be hinted again in Areas 02, 03, 04 ("as in Area 01"; "a second Champion"), which Check #8 element 8-V reads as repetition unless a Mention
  is recorded. Grep over the whole spec folder for `Level last shown in` or `| Mention |`: only `part-2/chapter-001-spec.md` matches, so of the 10 Chapter Specs the nine of Part 1 lack the table (Chapter 008 also: see FILE 2).
- Severity: between Minor and Major; taken Minor because the rule is not retroactive and asks only at creation and revision, 5.0a still says who is shown at what
  level and how, and Gate 1 reports a restated level to the author and never FAILs it. STRUCTURAL: no (a `/chapter-spec revise` ask per character).

**LP04-F04 | Minor | cat 7 | chapter-002-spec.md:36 (the field "New named things met by the reader this Chapter")**
- Quote: "the trees *Skyveil*, *Thornweft* and *Ironhush* (Area 05). Information only; nothing is counted."
- The Part 38 template (`spec-story-specification-law` line 173) fills this field "at completion" and reads "—" while the Chapter is open. The Chapter is unwritten
  and the field holds a populated list, including three trees that the plan leaves to the Area Maker (Area 05 anchor 2: "the Area Maker picks; ... up to three"; Settled
  note line 594: "where the Area Maker may name up to three"). The three picks match no plan note and look like the earlier written text's choices. Steers a little (pre-picks the trees). Chapters 001
  to 005 populate the same field with names (Grep, first line of each; Chapters 006 to 009 carry the label). STRUCTURAL: no.

**LP04-F05 | Info | cat 7 | chapter-002-spec.md:523 (also :610)**
- Quote: "Hercules holds the viewpoint in Chapter 002, Bison in Chapter 006 and Hercules in Chapter 008" (line 523); "Chapter 003's window (Phase Day 2 to 7)" (line 610).
- Dated notes of 2026-10-07 repeat other Chapters' plan as the parent then read. The parent has since replaced them (`part-1-spec.md:639` and `:679`: Chapter 006 has three
  viewpoints and Chapter 008 five; Chapter 003's present-time window is one day, `part-1-spec.md:67`). Chapter 002's own claim (Hercules holds the viewpoint in 002; the story
  clock ends on Phase Day 3) is still right. Observation only. Also the variance note of 2026-10-18 (line 706) counts the opposing force "twice" (Chapters 003 and 005); the parent, as amended to v1.11, also plans the hand behind the raids in Chapter 006
  and a battle in Chapter 009 (`part-1-spec.md:21`); the village line still has none, which is what the note protects.

**LP04-F06 | Info | cat 7 | chapter-002-spec.md:709-710**
- Quote: "the as-built notes this spec carried until its history was cleared on 2026-12-11" (line 710).
- The two 2026-12-12 notes record the author's "Cut them" answer and the correction of 19 Behavioral Plan rows; they name earlier Gate 2 syncs (2026-10-08, 2026-10-17). Lawful as an audit trail of
  this spec's own correction (an author ruling is kept), but a clean-slate Verify Grep for `Gate 2` and `as-built` lands on it. Not a defect; the counts in it were checked and agree.

READ IN FULL: E:\Code\saga-repo\.claude\story-memory\phase-section-part-chapter-area-specs\phase-1\section-1\part-1\chapter-002-spec.md (710 lines)

---

### Additional finding on FILE 1 found while checking FILE 2 (clean-body rule)

**LP04-F07 | Minor | cat 7 | chapter-002-spec.md:190 (also :315, :387, :462)**
- Quote: "no horn, tail or bull head is shown in this Chapter, and the ledger wins (Audit)." (line 190).
- `guardrail-story-spec-law.md` (the clean body, Part 38 Rule 38.14): no inline settled, open, asked or provenance or audit tag in the body; Chapter 008's own clean-body note (its line 792) sets
  "no pointer from the body to this section" as the grep. Line 190 carries an `(Audit)` tag, and lines 315, 387 and 462 point from the Present lines to a note ("each named under the Deferred note
  on their names"). Chapter 008's body has none (Grep of `(Audit|Settled|Open|Deferred|Variance|Skipped|Inherited|Name|From)[;,)]` hits only lines 660 and after). STRUCTURAL: no.

---

## FILE 2: chapter-008-spec.md (817 lines; ref 1.1.1.008)

### Checks that passed (evidence)
- Header: CONFIRMED; v1.0; Last Updated 2026-12-11; `Last Sync: none`; stamp `story start` (lines 4-8). Registry row (`_index.md:110`): CONFIRMED, v1.0, 2026-12-11, 0/6 Areas: agrees with the
  header and with the 6 Area blocks. All six `**Area status:**` lines read PLANNED (157, 237, 318, 398, 478, 560).
- Size and band: six Areas of 3,000 words (a custom figure, lawful for a whole Chapter: Part 38 template line 240 and line 363; Settled note line 708), Chapter target 18,000 = 6 x 3,000;
  0.55 x 18,000 = 9,900 and 0.72 x 18,000 = 12,960 as the header says; every Budget stretch is 0.72 of target (2,160); the three Scene Map budgets are 6,000 each = 18,000 with caps of 4,320.
  Scene ids S22 to S24 continue S1 to S21 (checked in the Scene Maps of Chapters 001 to 007; Chapter 009 starts at S25).
- Calendar: Year 1247, Melorany, Mavil, Day 21 = Phase Day 28 + 21 = 49; ((49 + 1) mod 7) + 1 = 2 = Mavil (weekday list in `worlds-calendar-law:138`); nests in Section 1.1's window and in the
  Melorany Day 1 to Day 31 span the parent settles for Chapters 006 to 008 (`part-1-spec.md:319`); not a Twin Oath (Sorvelle Day 16) or Gale Ascent (Mivoran Day 8) day. One date line only, as the Scene Map says.
- Chain: the Chapter 008 entry of `part-1-spec.md` (lines 145-159) agrees on purpose, window, threads, who is on the page and the five viewpoints, key events, reveals owed, opening hook, closing beat,
  pacing Medium, word budget 18,000, six-step Area outline and setup keys. The body has no inline tag and no pointer to the notes (Grep); the only notes are in the final section `## 7`, with `## 6 — Completion Record`
  reading "(at completion; not yet written)". Forbidden realm vocabulary: 0 hits. No contraction anywhere in either spec (Grep). No fight, so no Engagement Ledger or Situation line is owed.
- AL-5: all cited ledgers exist: `brackenhold`, `cindervast`, `ironshore` (`ledger-worlds-kingdom-state/`, positions agree with Area 06 anchor 1: `brackenhold.md:23`, `cindervast.md:113`, `ironshore.md:113`);
  `windward-range`, `aerie-palace` (Collective Behavior Code THE OPEN EDGE present), `aerie-plateau`, `azure-sky-palace`, `azorion`, `gale-kingdom`, `gale-kingdom-state`; the six Chapter 006 Kind files and their rows
  (`ledger-character-monster/_index.md:66-71`); the *Seal* row (`ledger-named-items/_index.md:132`); the uncle entry in `hercules.md` Section 7 (:377); Morwenna Keast (the Village Chief) and Lowen Wray in the
  side index. Every Signature code of the 42 table rows (Hercules, Bison, Aeries, Aalia, Valia, Varys) is present in its hero file (Grep -o); all 42 Fired cells read "—". The levels agree with the ledgers
  (Champion Level 8 High shown, Demigod Level 1 Mid true, for both exiles: `hercules.md:208`, `bison.md:229`), and the "last shown in" references of 5.0a point at real plan rows (Chapter 003 Areas 04 and 06,
  Chapter 005 Areas 03 and 04, Chapter 006 Areas 01 and 03).
- The 2026-12-11 Level-Once amendment is applied in the spec's own words: 5.0a says "not restated" with the Chapter and Area last shown, and the Settled note at line 817 records "no Mention is asked for any
  person and no Mention row is added" (the author's answer, applied to this Chapter at the orchestrating command's direction). Part 38's Level Table with a Mention column is therefore not carried; 5.0a stands in
  for it with equivalent content. Information only for Chapter 008.

### Findings (chapter-008)

**LP04-F01 (also at, chapter-008-spec.md:759 item (b), :279, :734)** - Quote: "the Evolution Entries (Section 14) of both files for the cells the rulings reach, ruled by the author at Check #21 (`[EVOLVE]`); the entries
are ledger text written at the one Gate 2" (line 759 (b)). The hero ledgers already hold the Chapter 008 rulings of 2026-10-21 and 22 as Evolution Entries with Area Ref `not yet shown`: `hercules.md:1180-1183`
(Entries 9 to 12: the unwatched-hour opening, the reversion trigger, the village hold, the end of the hour), `bison.md:1272-1273` (Entries 11 and 12), `varys.md:1158-1159` (Entries 5 and 6) and the 2026-12-11 correction
entries `varys.md:1161` (Entry 8) and `valia.md:1191` (Entry 7). Same root cause as chapter-002 (see LP04-F01 above).

**LP04-F02 (also at, chapter-008-spec.md:464, :699, :761)** - Quote: "the Check #21 enquiries deferred in `hercules` and `bison` (Deferred rows 3 and 4) stay flagged" (line 699); "`aalia` (the address items, Deferred row 1)" (line 761; also line 464).
All eight hero Deferred tables are empty (see FILE 1, F02). Weaker here than in Chapter 002: these rows would be recreated at the Gate 2 of the earlier Chapters (006) once those are rewritten, so the pointer is a forward
reference; but nothing in the spec says so, and the author's `[DEFER]` rulings of 2026-10-22 (line 806) are the only surviving record.

**LP04-F08 | Minor | cat 7 | chapter-008-spec.md:649 (also :773, :784, :785, :802)**
- Quote: "the temp copy is left in place and is no longer the spec" (line 649).
- The notes point to four temp files, "left in place": `.claude/temp/chapter-008-spec-DRAFT.md`, `section-spec-amend-DRAFT.md`, `part-spec-amend-DRAFT.md` and `chapter-007-completion-DRAFT.md`; two variance notes
  (lines 784 and 785) send the reader to them for "the originals and the proposed wording, edit by edit (edits SS-2 to SS-11, PS-2 to PS-7)". Glob of `**/*DRAFT*` under `.claude` finds no file, and `.claude/temp/`
  holds only `starward-codex-canon-paths.patch`, `reset-story-verification-y4uc2ihv/`, `prose-facts.md`, `prose-facts-decisions.md` and the run protocol. A pointer to files that no longer exist. The substance mostly survives
  (each variance note quotes "Original beside it"), so the harm is low. STRUCTURAL: no. Also found, not audited (other group): `chapter-007-spec.md` (2 hits of `DRAFT.md`) and `part-2/chapter-001-spec.md` (1 hit).

**LP04-F09 | Minor | cat 7 | chapter-008-spec.md:380 (also :460)**
- Quote: "`B39-L14-DELTA-99` and `B39-L14-WITNESS-02` of the Aeries to Aalia row (the delta returns behind their door)" (line 380); line 460: "`B39-L14-WITNESS-02` (the delta behind their door)".
- `aeries.md:633-638` and `aalia.md:676-681` register the L14 dimensions "per relationship at 11.4a" as the bare names `B39-L14-DELTA` and `B39-L14-WITNESS`; Grep for `B39-L14-DELTA-99` and `B39-L14-WITNESS-0` finds `WITNESS-02`
  only in `varys.md` and `valia.md`, and `DELTA-99` only in `hercules.md`, `bison.md`, `valia.md` and `varys.md`; neither code is in `aeries.md` or `aalia.md`. The two lines cite the Varys and Valia numbers for the Gale couple, so
  Gate 1 Check #20 element 20-8 (provenance integrity) would meet a code with no registration. Information lines, not Signature rows; the 13 Signature rows of Areas 03 and 04 are all registered. STRUCTURAL: no.

**LP04-F10 | Info | cat 7 | chapter-008-spec.md:125 (also :123, :155, :316)**
- Quote: "The shown levels of Hercules and Bison appeared on the page in Chapter 006 and are not stated again here" (line 125).
- Past tense for Chapters that are unwritten: the lead note and the Viewpoint lines of Areas 01 and 03 say "appeared on the page" and "shown on the page in Chapter 006 / 005", while the 5.0a rows themselves say "planned on the page in
  Chapter 006". The heading "5.0a ... (Part 29 Rule 29.12.1.3; v0.1, 2026-10-21)" carries the draft's version label, not the spec's v1.0. Neither steers anything (the plan order puts those Chapters first). Observation only.

### Observations that are not findings (checked, lawful)
- Line 24: "(the calendar ledger's Current Position reads 1247.2.21 / PD 49)" describes the ledger as it will stand after Chapter 007; the Current Position table is now empty (`ledger-worlds-calendar/_index.md:64-65`),
  which is the story-start state. A forward statement, not residue.
- Line 8: the *Seal* row "the register now holds it" is true (`ledger-named-items/_index.md:132`); the pre-draft exception blocks and uncle entry are in `hercules.md` and `bison.md`.
- The "Living note of Chapter 006" in the six Kind files and `skyvein-forest` (lines 199, 759 (j), 766) no longer exists (Grep: 0 hits), because it is written history; the Chapter 006 Gate 2 will write it again before this Chapter's
  Gate 2 corrects it, so it is a lawful forward plan.
- Size target 3,000 per Area is outside the default trio 1,600/1,800/2,000 and lawful: a whole Chapter may carry a custom figure (Part 38 lines 240 and 363) and the Settled note at line 708 records the author's choice.

READ IN FULL: E:\Code\saga-repo\.claude\story-memory\phase-section-part-chapter-area-specs\phase-1\section-1\part-1\chapter-008-spec.md (817 lines)

---

## FOR ANOTHER INSTANCE (seen while verifying; not audited)
- The Level Table with a Mention column is absent from all nine Part 1 Chapter Specs (only `part-2/chapter-001-spec.md` carries one); the author's 2026-12-11 answer was applied to Chapters 004, 007 and 008
  only (per `chapter-008-spec.md:817`). `chapter-006-spec.md` 5.0a rows 01, 03 and 05 still state Champion Level 8 High for both exiles (Grep lines 125, 126, 134, 139), while Chapter 002 plans the first showing.
- `chapter-007-spec.md` (2 hits) and `part-2/chapter-001-spec.md` (1 hit) point to `*-DRAFT.md` temp files; none exists under `.claude`.
- The eight hero ledgers' Section 12 Deferred tables are empty by the clean-slate Scrub rule, so every Chapter Spec note that cites "Deferred row N" of a hero file has a dangling pointer (specs of 003 to 009 likely).
- `ledger-character-side/_index.md:206-218` rows carry descriptors first set in written prose (for example Lowen Wray "comes up to the well at first light with a mug of barley water"). Lawful by the Scrub "keep descriptive
  facts" rule; the ledger instance may judge whether those details are plan or leftover.

---

## CONSOLIDATED FINDINGS (final ids; the per-file sections above give the evidence)

| Id | Sev | Cat | Where | One line | STRUCTURAL |
|---|---|---|---|---|---|
| LP04-F01 | Major | 7 | chapter-002-spec.md:657 (also :682, :693, :168; chapter-008-spec.md:759, :279, :734) | Notes order Gate 2 to write Evolution Entries that Section 14 of the hero ledgers already holds (hercules 3, 9-12; bison 4, 5, 11, 12; varys 5, 6) | no |
| LP04-F02 | Minor | 7 | chapter-002-spec.md:655 (also :656-657, :600, :244, :694; chapter-008-spec.md:464, :699, :761) | Notes assert ledger state the scrub changed: `pending redraft` marks, Section 12 Deferred rows, the Aegon row | no |
| LP04-F03 | Minor | 7 | chapter-002-spec.md:101 (also :109, :116, :114) | No Level Table or Mention column; 5.0a plans the Champion rank re-hinted in Areas 02-05 against the author's 2026-12-11 level-once answer | no |
| LP04-F04 | Minor | 7 | chapter-002-spec.md:36 | "New named things" field populated with three tree picks the plan leaves to the Area Maker; schema says "—" while open | no |
| LP04-F05 | Info | 7 | chapter-002-spec.md:523 (also :610, :706) | Dated notes repeat other Chapters' plan as the parent has since replaced it | no |
| LP04-F06 | Info | 7 | chapter-002-spec.md:709-710 | Post-scrub audit trail names earlier Gate 2 syncs | no |
| LP04-F07 | Minor | 7 | chapter-002-spec.md:190 (also :315, :387, :462) | `(Audit)` tag and pointers to the notes inside the body | no |
| LP04-F08 | Minor | 7 | chapter-008-spec.md:649 (also :773, :784, :785, :802) | Pointers to four `*-DRAFT.md` temp files that no longer exist | no |
| LP04-F09 | Minor | 7 | chapter-008-spec.md:380 (also :460) | L14 codes of the Varys/Valia pair cited for the Aeries/Aalia row; not registered in their ledgers | no |
| LP04-F10 | Info | 7 | chapter-008-spec.md:125 (also :123, :155, :316) | Past tense for unwritten Chapters; draft version label "v0.1" on 5.0a | no |

Counts: Critical 0 · Major 1 · Minor 6 · Info 3.

NOT READ: none. Both group files read from line 1 to the last line. Parent `part-1-spec.md` read at lines 1-62, 65-80 and 145-160 and by Grep for the rest (targeted, as the launch prompt allows).


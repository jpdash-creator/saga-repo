# Gate 2 post-write audit — Chapter 004, *The Measure of a Gift*

**Verdict: FAIL — the written pair passes read-back; the ledger/spec sync is not ready to close.** Kerra's on-page *Midrib Stay* is missing its first-appearance update in both registers. The written bout opponents and some move-user references are not reconciled. The three Check #21 evolutions, keeper attribution, Valia ruling sequence, and all nine Check #20-1 code copies pass.

**Position:** Starward Saga → Phase 1, *The Roots of Becoming* → Section 1, *Azure Sky and Gale* → Novel-Part 1, *The Two Mornings* → Chapter 004 · **1.1.1.004**. Independent read-only checkpoint 3.  
**Pin:** `devin/1798091465-chapter-004` at `40f24fd63b64ffff61617680636c7d3dc0634124`; base `origin/main` at `08258bbe82d08d13066566bca68c4bae1fceb06f`. Both remote refs matched `git ls-remote`. Read pinned Git objects; left the main checkout untouched. No repo writes, commits, PRs, graph refresh or scoring.

Graph lookups: `/create-chapter`; `continuity-checker`; `1.1.1.004`; `The Measure of a Gift`; `Check #20-1`; `Check 20`; `Check 21`; `Tier D`; `Aegon`; `Varya`; `Valia`; `Yun Ashvale`; `Max Pryce`; `Aster House`; `Nine Halls`; `Sapphire Ascent Foundation Yard`; Parts 2, 30, 38, 39, 41, 43; Rules 8.2.3, 9.10, 9.13, 42.12.4.3 and 42.12.5.1. Used lookups for routing only. The session log was audited for its claims, not used as a canon source.

## Block A — Completeness Indicator

| As written or begun (advisory) | Count |
|---|---:|
| Areas in Chapter 004 | 6 of ~6 |
| Chapters in Novel-Part 1 of Section 1 | 4 of ~9 |
| Novel-Parts in Section 1 of Phase 1 | 1 of ~4 |
| Sections in Phase 1 | 1 of ~8 |

**Ledger obligation: pending merge.** Chapter registry has 6/6; parent rows unchanged as required for this lane (command L393–402; role L805). CDL-2 and section aggregate pending, not scored here.

## Block B — Tier Scope Brackets

- **Section 1 (1.1):** undeclared | reason: plan list is the guide | list length 4 (information only).
- **Novel-Part 1 (1.1.1):** undeclared | reason: plan list is the guide | list length 9 (information only).
- **Chapter 004 (1.1.1.004):** tentative 5–7 Area blocks | rationale: six planned across the ward and first morning at the rack, allowing a join or division | last readjusted: spec-build. Six observed.

Sources: spec L90–98; Section Spec L51–135; Novel-Part Spec L31–176; Part 2 L1162–1171, L1292–1296, L1319–1322; Part 30 L112.

## Written pair and plan

In the tables, **MD** means the pinned Chapter Markdown, **Spec** the pinned Chapter 004 Spec, and **Log** the pinned session entry. Full paths and hashes are below.

| Item | Result and evidence |
|---|---|
| Path, header, no standalone Areas | **PASS** — one pair under `projects/novel-starward-saga/phase-1/section-1/part-1/`; no Chapter 004 Area directory/file in the live tree. MD L1–8 and DOCX title paragraphs give the same position and title. |
| Read-back and markers | **PASS** — 282 body entries in each, matching normalized text and structure, two visible breaks, one ward ornament, no Area titles, MD markers at L10, 110, 200, 314, 400, 508; no DOCX markers. |
| Opening date vs governing plan | **PASS** — MD L12 and DOCX first body entry are *Year 1247, Ilovany, Nuvil, Day 2*, matching pre-write and pinned Spec L23, 144. Day 8 is Orvil at MD L114. Chapter 003's closing present segment is PD 2 and Valia leaves for the hospital there (Ch003 MD L240, 452–460); the global clock was PD 3, so the planned return to PD 2 is informational, then the clock advances to PD 8 (Spec L23; Part 41 Rules 41.3.1.4, 41.6.1.2–3). |
| Opening date vs exact Gate 1 relay | **FAIL — evidence not present at this pin.** No confirmed Gate 1 date relay or confirmed staged chapter is in the pinned diff. The two tracked Gate 1 attachments are scoped Check #20-1 reports. This is a missing comparison operand, not a date discrepancy; the prose, pre-write spec and as-built calendar independently agree. |
| S11 / Area 01 | **PASS** for the planned ward beats and viewpoint: summons, walk, Aster House and titles; empty bed and no cause disclosed; failed quick repair, sustained hold, hour skip, questions unanswered, dusk exit (MD L12–108; Spec L144, 178–190). |
| S12 / Area 02 | **PASS** — six days later; Yun's first paragraph and the cut to Varya; Rothe continues his round; practice rack, three widths and fourth crate unopened, bench company, differing wants and hanging question (MD L110–198; Spec L140–145, 257–305, 973). |
| S12 / Areas 03–04 | **PASS** for scene continuity: matched-ability salutes, Kerra's clean touch, wrist check and “not yet,” then the heavier pupil sits and rubs his wrist before Bennet takes over; Bennet's first touch confirmed and he answers Aegon (MD L198–398; Spec L337–490, 718, 988). |
| S12 / Areas 05–06 | **PASS** — five rotate, Max spares the disarmed pupil, glancing contact does not decide it, Yun calls a draw at Max's request; she reads the bout, gives the first-year outlooks, leaves questions unanswered; Varya keeps one thing unsaid and Aegon stays (MD L398–584; Spec L524–678). |
| Word bands | **PASS** — `measure_whole` counts 1,766 / 1,652 / 1,656 / 1,657 / 1,738 / 1,729 against six 3,000-word targets (55%–72%, 1,650–2,160 each, all named stretches). Total **10,198** vs **9,900–12,960**, no exception. Builder tokenizes prose after its front matter, ignores markers, headings, date lines and separators, and uses its own word counter. Matches Spec L718 and Log L5. |

## Author rulings

| Item | Result and evidence |
|---|---|
| Yun’s friendly contractions | **PASS** — `ledger-character-side/yun-ashvale.md:1000`, Entry 3 CHANGE, author, Chapter-only citation. Scoped to her friendly intake readings, not the formal register. Compare MD L548–564, Spec L988, Log L7. |
| Aegon's plain explanation | **PASS** — `ledger-character-hero/aegon.md:1200`, Entry 4 CHANGE, author, Chapter-only citation. MD L212–216 carries both plain sentences in his turn; the evolution does not extend to a new technical register. |
| Varya's “my father” | **PASS** — `ledger-character-hero/varya.md:1140`, Entry 4 ADD, author, Chapter-only citation. MD L182–188 is an informal third-person reference with Aegon, not a change in direct address; CAT-5 stands. |
| Manuscript L199 keeper attribution; bench seam | **PASS** — pinned MD L208 names the keeper, not Kerra; L204 also attributes the terms to him. Staged L199 maps to written L208 (+9). The same offset maps staged L303 to MD L312 (heavier pupil, beside Kerra, wrist); Bennet takes over at L314–316. Log L6 uses manuscript numbering, not Markdown numbering. |
| Valia, Entry 3 then Entry 7 | **PASS** — `ledger-character-hero/valia.md:1230,1234` and Spec L987 preserve the October 21 expansion to the span at dusk with Varys alone, then the December 11 supersession of **only** the span portion. Behind their door with Varys alone stands; daytime register on the span stands; Entry 3 stays history and items 5/8 stay deferred. Entry 9 (L1236) and §3 L203 predate the post-write diff; L205 records page use, not another training entry. |
| Check #20-1 nine exact code copies | **PASS** — the nine code cells, after stripping Markdown column padding, match the rerun's exact strings byte for byte, and each rerun string matches the original reviewer correction (six) or unchanged pass (three). Original L3–15, rerun L3–21. The nine named pupils' descriptions and conditions agree with MD L412–514 and L548–562. Scope: validated-string carry-forward, not a fresh Gate 1. |

| Pupil | Original report line → rerun line → Tier D row | Result |
|---|---|---|
| Hedran Wrenstave | 31 → 26 → 121 | PASS |
| Almet Drayfen | 39 → 28 → 122 | PASS |
| Ostrel Ternlow | 47 → 30 → 123 | PASS |
| Jorven Bramfold | 55 → 32 → 124 | PASS |
| Audren Fenbuck | 63 → 34 → 125 | PASS |
| Isbet Holtwick | 69 → 36 → 126 | PASS |
| Noll Tallowby | 77 → 38 → 127 | PASS |
| Lisset Wainsedge | 83 → 40 → 128 | PASS |
| Brina Cobblett | 89 → 42 → 129 | PASS |

## Branch-diff ledger and spec audit

Ledger paths below are relative to `.claude/story-memory/`. Each changed ledger, registry, spec and session-log file is covered. Unchanged evidence is noted where it leaves a changed record incomplete or contradicts a closure claim.

| Path | Result and evidence |
|---|---|
| `ledger-character-hero/aegon.md` | **PASS** — L600 ward address, alarm stop and bench conduct map to MD L38, 74, 212–216, 578. L1200 evolution passes above. |
| `ledger-character-hero/valia.md` | **PASS** — L205 pointer, L603 events and L1204 state match MD L60–102. Existing Entry 9 is historical/off-page; page use is not new training or mastery. |
| `ledger-character-hero/varya.md` | **PASS** — L583 and L1110 reflect MD L38, 90, 442–478, 572–584; L1140 evolution passes above. |
| `ledger-character-side/_index.md` | **PASS** for the five changed entries: Kellan and Max (L63, 65; MD L116, 148, 398–506), Roke's mended/bedridden condition (L148; MD L78–100), Kerra and Bennet's Chapter-first wins and current notes (L151–152; MD L208–312, 316–388). **FAIL** for missing reciprocal user pointers: changed move rows name the index for Kerra and Bennet, but neither whole-record row carries the matching Manual Kit / register pointer. See move audit below. |
| `ledger-character-side/_tier-d.md` | **PASS** for the nine exact copied codes and descriptive/current-state rows (L121–129); Hobb's bound shoulder and the fourth driver asleep are supported by MD L48–52, with no on-page Emmet name/realm (explicit no-Mention when unnamed, Spec L980); ward debut dates/current notes for Berta, Ida and Rafe map to MD L14–16, 50–74, 92–100. Scoped LINK-PRIOR/STEP at L256 exactly implements Spec L978 without inventing kits/mastery. **FAIL** for the remaining Tier D handoff: no current row matches either unnamed bout opponent despite Spec L397, 490 requiring one apiece; L65–66 are withdrawn working names, not current user records. Berta's carried descriptor at L56 also says she reads back six days of care, but MD L100 only has Valia give instructions and Berta hand over the case. Rafe's carried breath/wax details (L58) are not on the written page; they should not be represented as this Chapter's observations. |
| `ledger-character-side/kellan-rothe.md` | **PASS** — L5–6 and L382: first shown as Head Elder, on the round, and unspeaking at MD L116. |
| `ledger-character-side/max-pryce.md` | **PASS** for L5–6, 168, 463: debut, restraint, request for ruling, draw and fatigue (MD L148, 488–506). **FAIL** for current pointer wording at L62: still says the four now-written moves are “proposals until the Area is written” and does not point back to the register. Part 42 requires a pointer, not duplicate move blocks or a new kit. |
| `ledger-character-side/yun-ashvale.md` | **PASS** — L392 and L1000 match all three rulings and the draw/first-year readings (MD L280, 368–374, 502–504, 514–574). |
| `ledger-manuals/cultivation/moves/advanced/HEA.csv` | **PASS** — L8 changes only the first appearance of *Resolute Mending*, matching MD L70, the register L100, and Valia L205. No manual/title/mastery change. |
| `ledger-manuals/moves/basic/STS.csv` | **PASS** for the 12 touched `first_area` cells (L3, 5, 7, 24, 26, 28, 44–49); no other cell changed. **FAIL** for missed *Midrib Stay* L2 (`MV-BAS-STS-001-01`), still “Not yet established” after MD L306–308. |
| `ledger-manuals/moves/intermediate/STS.csv` | **PASS** — all seven touched cells only set `first_area` to this Chapter (L2–3, 5, 7, 15, 18, 22; MD L424–488); no new kit/mastery. |
| `ledger-named-items/_index.md` | **PASS** — L129 retains *First Grip*'s debut at 1.1.1.003 (Ch003 MD L346) and records Isbet's use at MD L126–134, 548–550. No new item or manual title is named. |
| `ledger-named-moves/_index.md` | **FAIL** — all 20 changed debut rows have matching prose and CSV IDs (L100–106, 108–120), and the L159 explanatory pointer for Valia is correct. But the 21st debut, *Midrib Stay* L107, still says “Not yet established”: MD L306–308 expressly names and demonstrates it, Spec L348/366 permits it, and it is absent from earlier live Phase 1 prose. Named-on-page trigger applies even to demonstration, per Part 42 Rules 42.12.4.2, 42.12.5.1 and ledger update law L108–120. In addition the register still treats Area 05 users as unnamed generic pupils: L117 actually maps to Almet (MD L424), L115 to Hedran (MD L434), and L109 includes Ostrel (MD L448), but their active Tier D rows lack pointers; L116 and L118 can use an appropriate institutional/role pointer rather than guessing individuals that MD L466 does not name. Reconcile known users and preserve as-yet-unnamed roles rather than assigning new names. |
| `ledger-people-society-faction/_index.md` | **PASS** for Aster House first shown at L38, MD L26–38 (as opposed to the generic hospital report in Chapter 003); date metadata at the index row still reads 2026-12-13 while owner file is 2026-12-24. |
| `ledger-people-society-faction/aster-house.md` | **PASS** — L6–10, 71, 147 distinguish pre-created ledger from first prose appearance; Thaxter reports and Norcott moves the children without prognosis (MD L26–100). |
| `ledger-people-society-faction/azure-sky-kingdom-state.md` | **PASS** — L8, 741: existing public Healer Prime address is used at MD L38, not a new address form. |
| `ledger-people-society-faction/nine-halls.md` | **PASS** — L6, 312 reflect MD L116–124, 280–504, 514–574; no change to the existing Headmaster/Head Elder ruling. |
| `ledger-worlds-calendar/_index.md` | **PASS** — L66, 194, 204, 214, 227, 243–244: PD 2 and PD 8 present; rollups PD 1–8; open Chapter window PD 2–8; last-written position and story clock PD 8. Segment parentheticals are not Area/scene codes. |
| `ledger-worlds-location/_index.md` | **PASS** for all three first shown appearances at L94, 98–99 (hospital ward shown MD L26–38; foundation yard/Academy MD L116–128). Date cells are still 2026-12-12, not the 2026-12-24 update of the records. |
| `ledger-worlds-location/azorion.md` | **PASS** — L7, 41 page note does not establish new site detail. |
| `ledger-worlds-location/azure-sky-kingdom.md` | **PASS** — L7, 237 reflect Aster ward and Academy intake, Healer Prime, judge and morning round (MD L26–38, 116–128). |
| `ledger-worlds-location/sapphire-ascent-academy.md` | **PASS** — L5–8 correct first appearance and floor record (MD L116–128 and bouts). |
| `ledger-worlds-location/sapphire-ascent-foundation-yard.md` | **PASS** — L5–8 correct first appearance, issue and three bouts with Yun and Kellan (MD L116–128, 198–504). |
| `phase-section-part-chapter-area-specs/_index.md` | **PASS** — L110 COMPLETED, v1.1, 2026-12-24, 6/6; parent specs and rows untouched, per create-chapter L393–402. |
| `phase-section-part-chapter-area-specs/phase-1/section-1/part-1/chapter-004-spec.md` | **PASS** for COMPLETED and sync stamp (L4–6), six Chapter-cited Area statuses, scene/date and word summaries, reader knowledge/digest, and ruling notes L987–988. The fired cells point at the ward/bench/bout beats by block (L234–243, 316–323, 409, 414–416, 502, 508–510, 598–606, 615–619, 690–701). **FAIL** for as-built named-things line L724: it delegates the sword debuts to a register that omits *Midrib Stay* and does not explicitly identify the Headmaster office introduced at MD L116 (Spec L42, 866). Include the omitted debut/title or make the corresponding records complete. |
| `session-log/2026-12-24_create-chapter_1.1.1.004.md` | **PASS** for checkpoint status, exact counts, manuscript attribution, Check #21, Check #20-1, calendar, ward/floor changes, and not writing parent specs (L3–10). **FAIL** as evidence of a closed named-move batch or full Gate 1 result list: L9's summary omits the missed move, L6 provides a summary only, and command L411–415 and the session-log guardrail L33–35 require the full named results at closeout. L10 explicitly makes the independent review/CDL-2/archive/graph work pending, so this is not evidence those lanes were claimed complete. Validator result in L9 is reported, not independently rerun at this pin. |

**Recommended next action:** Return the ledger/spec-sync lane for a targeted repair: record *Midrib Stay* in both first-appearance fields, reconcile the unnamed opponents and known move-user pointers without inventing names or kits, and complete the as-built named-things line and stale ward descriptors. Supply the exact Gate 1 date relay and named results before claiming closeout; no prose rewrite is necessary for the confirmed ledger findings.

## Reproduction and limits

The environment reported `python-docx is NOT installed. Install it with:  pip install "python-docx>=1.1.0"`. To remain read-only, no install was made. Used Python ZIP/XML to extract the pinned DOCX paragraphs and fed them with the pinned Markdown and spec to the unchanged Chapter Builder `check_chapter` and `measure_whole` functions in memory. This checks text and structure, not rendered Word pagination. Output:

~~~
PASS: Chapter Header Block present (md and docx) — both files open with it
PASS: opening date line follows the header block — md and docx: Year 1247, Ilovany, Nuvil, Day 2
PASS: scene breaks agree — md 2 '---', docx 2 '*   *   *'
PASS: Area markers: md one per Area block in order, docx none — md markers 01, 02, 03, 04, 05, 06; docx markers 0
PASS: no 'Area N' title line — md 0, docx 0
PASS: chapter header values agree — phase, section, part and chapter
PASS: body text and structure agree — Markdown 282 entries, DOCX 282 entries
result: PASS
standalone Area 004 paths: 0
~~~

`git diff --check 08258bb..40f24fd -- .claude projects`: `diff check status=0`. `git status --porcelain=v1`: no output. The 48-path branch diff has 30 source/prose/evidence paths and 18 generated graph outputs. Saw no change in `canon-graph/unresolved.tsv`; its one existing entry is unrelated. Did not run the writer's final refresh, changed-files AI pass, native DOCX CLI, full Manual Ledger validator, or full Gate 1 rerun. No Gate 2 completion or durable verified-read-cache publication claimed. Whole-file machine coverage is distinguished below from direct semantic review; targeted canon excerpts are not certified whole-file reads.

## Pinned source and read log

Ranges are inclusive, in chunks of at most 120 lines. “Diff + scan” means every changed hunk was reviewed and the pinned file was ingested separately for the range/hash inventory; it is not a claim of full line-by-line semantic reread of unchanged ledger background. DOCX ranges are paragraph ordinals, not Word display lines. Lookup results are search hits only, not a whole-file read or an authority.

| Path | Blob SHA at `40f24fd` | Range(s) | Coverage |
|---|---|---|---|
| `.claude/agents/continuity-checker.md` | `8ee50c0ba9fa043449b3d17605634800626df4c1` | 65–120, 121–204, 772–805 | Gate 2 role excerpts |
| `.claude/canon-manifest/dependency-graph.json` | `43dff182cf5c71c364464d8a4b1175417f036c8d` | 1–120, 121–240, 241–360, 361–480, 481–600, 601–720, 721–840, 841–960, 961–1080, 1081–1200, 1201–1320, 1321–1440, 1441–1560, 1561–1680, 1681–1800, 1801–1920, 1921–2040, 2041–2160, 2161–2280, 2281–2400, 2401–2520, 2521–2640, 2641–2760, 2761–2880, 2881–3000, 3001–3120, 3121–3240, 3241–3360, 3361–3480, 3481–3600, 3601–3720, 3721–3837 | Full fresh machine parse |
| `.claude/canon-manifest/domain-map.json` | `036233a8f39c684e6f8b190839f171135ec563a8` | 1–120, 121–240, 241–272 | Full fresh machine parse |
| `.claude/canon-manifest/ledger-architecture-map.json` | `ab07f4c179e75e50cec60d9cb6ae6f2f8a86f94b` | 1–120, 121–163 | Full fresh machine parse |
| `.claude/canon-manifest/skill-index.json` | `077a29c05f63cfd135ee057038e1b5fdc97bc2b6` | 2–9, 148–151, 228–231, 533–536, 571–574, 5028–5035, 5822–5825, 48563–48570, 48574–48577, 77815–77822, 80173–80176, 80499–80502, 80612–80619, 81645–81648, 82238–82241, 82672–82679, 82683–82686, 82849–82852, 92521–92528, 92532–92535, 92673–92676, 93157–93160, 94025–94032, 94586–94589, 95006–95009, 95859–95862, 96512–96519, 96873–96876, 97146–97149, 107699–107706, 108144–108147, 108737–108740, 109293–109296, 109753–109760, 112113–112116, 112377–112380, 113686–113693, 114009–114012 | Targeted Part/Area header rows |
| `.claude/commands/create-chapter.md` | `e18676c3246097e168aad8c2f663072746988562` | 345–429, 451–464 | Gate 2 sequence/rules |
| `.claude/guardrails/_index.md` | `dd9790eb916b8ed9cb13bb75ab067e887fcdcfef` | 1–38 | Targeted |
| `.claude/guardrails/audit/guardrail-audit-gate-law.md` | `4ca81a6fb1cf37572797e6ad12b1b8dbde66419e` | 390–415 | Targeted |
| `.claude/guardrails/audit/guardrail-forced-read-discipline.md` | `fe0d6b1efb6bab0a7698729110a15d5de11aaa38` | 1–54, 132–166, 188–201 | Targeted |
| `.claude/guardrails/ledger/guardrail-ledger-update-law.md` | `2fc370f19642963be3d1761d45e62b62e0f2ea6c` | 105–124, 150–167 | Targeted |
| `.claude/guardrails/ledger/guardrail-session-log-not-canon.md` | `f67d0164906aff1cd6baa5d6d8fe5eca7dff6777` | 1–46 | Direct, complete |
| `.claude/guardrails/tools/guardrail-canon-graph.md` | `5cdecc9db05727af2507ce2f9debec3a82339fa6` | 1–102 | Direct, complete |
| `.claude/skills/manual-and-weapon-style-law/SKILL.md` | `8a2ea7b67a60d15cd05d3951a08e1e17f6031ffb` | 1235–1250 | Targeted |
| `.claude/skills/narration-novel-book-structure-law/SKILL.md` | `fdc20da4cd300a5b2744becf55b845679a1dbd4a` | 1156–1177, 1271–1300, 1314–1327 | Targeted |
| `.claude/skills/narration-novel-macro-story-law/SKILL.md` | `8eb326e0e9f1b8792960e784e455cba43c96eccd` | 112 | Targeted |
| `.claude/skills/worlds-calendar-law/SKILL.md` | `3ae378da2f07d862cb6407a10a5ca722fc3b8257` | 77, 138–146, 162–168, 225–229, 251, 282–298 | Targeted |
| `.claude/story-memory/ledger-character-hero/aegon.md` | `9b31e1816f406d9c8a7410ff6bb102d7ac43a0a5` | 1–120, 121–240, 241–360, 361–480, 481–600, 601–720, 721–840, 841–960, 961–1080, 1081–1200, 1201–1205 | Diff + scan |
| `.claude/story-memory/ledger-character-hero/valia.md` | `a5b561cd3d43b0cb4d590245b5e18b68e4370981` | 1–120, 121–240, 241–360, 361–480, 481–600, 601–720, 721–840, 841–960, 961–1080, 1081–1200, 1201–1240 | Diff + scan |
| `.claude/story-memory/ledger-character-hero/varya.md` | `df31a26eaae3bb346975acddc2a1759e6039b9b7` | 1–120, 121–240, 241–360, 361–480, 481–600, 601–720, 721–840, 841–960, 961–1080, 1081–1146 | Diff + scan |
| `.claude/story-memory/ledger-character-side/_index.md` | `30dd80d3f6a36a4ba5862474f5e94cd1c9cd6e08` | 1–120, 121–240, 241–360, 361–365 | Diff + scan |
| `.claude/story-memory/ledger-character-side/_tier-d.md` | `1d2c2d72d3feeabdee595387479fea44cb9b4c5c` | 1–120, 121–240, 241–256 | Diff + scan |
| `.claude/story-memory/ledger-character-side/kellan-rothe.md` | `90935d25d7c3f500ff0edae2e33896a03ce5c777` | 1–120, 121–240, 241–360, 361–480, 481–600, 601–720, 721–840, 841–960, 961–1080, 1081–1114 | Diff + scan |
| `.claude/story-memory/ledger-character-side/max-pryce.md` | `c95ee079808f589243c5e2d4063071a55e3db106` | 1–120, 121–240, 241–360, 361–480, 481–496 | Diff + scan |
| `.claude/story-memory/ledger-character-side/yun-ashvale.md` | `c63fce1cf6fcb8e6c870c7ec6ebf6861a630a4d0` | 1–120, 121–240, 241–360, 361–480, 481–600, 601–720, 721–840, 841–960, 961–1002 | Diff + scan |
| `.claude/story-memory/ledger-manuals/cultivation/moves/advanced/HEA.csv` | `975c3f715f6789d1f84a329c2e173107f489de2a` | 1–88 | Diff + scan |
| `.claude/story-memory/ledger-manuals/moves/basic/STS.csv` | `76cfc7ec33f97a4a8c87049d2f2ab3889e23d4f0` | 1–83 | Diff + scan |
| `.claude/story-memory/ledger-manuals/moves/intermediate/STS.csv` | `cce3959e576f1a2a877460c0089d8127c93f5b58` | 1–79 | Diff + scan |
| `.claude/story-memory/ledger-named-items/_index.md` | `751bef74b96f06146cf4645d348c01089b0d51ac` | 1–120, 121–143 | Diff + scan |
| `.claude/story-memory/ledger-named-moves/_index.md` | `5051a9fb422c27792e2c8bfe59b66d1f16da8fd6` | 1–120, 121–177 | Diff + scan |
| `.claude/story-memory/ledger-people-society-faction/_index.md` | `1ce53dc7403fcb0bb012e925cf6bee5e5100ec48` | 1–103 | Diff + scan |
| `.claude/story-memory/ledger-people-society-faction/aster-house.md` | `9b8765ff1e85d44e4b27b3f5865e55d32f93f4f1` | 1–120, 121–151 | Diff + scan |
| `.claude/story-memory/ledger-people-society-faction/azure-sky-kingdom-state.md` | `a059b0ffd29c89f06210cde436b930d6a5de5012` | 1–120, 121–240, 241–360, 361–480, 481–600, 601–720, 721–741 | Diff + scan |
| `.claude/story-memory/ledger-people-society-faction/nine-halls.md` | `0bedc772a4fd6f1a9eaba364b4b61fff4ac63e20` | 1–120, 121–240, 241–312 | Diff + scan |
| `.claude/story-memory/ledger-worlds-calendar/_index.md` | `5233194c6cb5488b4070a3a89a4d390bb57c5c10` | 1–120, 121–240, 241–255 | Diff + scan |
| `.claude/story-memory/ledger-worlds-location/_index.md` | `09913491c03e8ca923fcca4a857b676f0d1ef8b6` | 1–120, 121–240, 241–263 | Diff + scan |
| `.claude/story-memory/ledger-worlds-location/azorion.md` | `2306d9cb9a78b5892c3681b2ef3e2b763c0359ec` | 1–120, 121–208 | Diff + scan |
| `.claude/story-memory/ledger-worlds-location/azure-sky-kingdom.md` | `ebc65156aa8c338e10dffc6d6828b56e4e93e13a` | 1–120, 121–237 | Diff + scan |
| `.claude/story-memory/ledger-worlds-location/sapphire-ascent-academy.md` | `a4e214a3c793866099a5ddce81b41da7f11a74a6` | 1–120, 121–179 | Diff + scan |
| `.claude/story-memory/ledger-worlds-location/sapphire-ascent-foundation-yard.md` | `51764a5e7cf8b547f3bd7efc503e8572671f21ba` | 1–120, 121–121 | Diff + scan |
| `.claude/story-memory/phase-section-part-chapter-area-specs/_index.md` | `15bdddb9677f0440ea8acd3ae04c0bfe8d88f1e0` | 1–116 | Diff + scan |
| `.claude/story-memory/phase-section-part-chapter-area-specs/phase-1/section-1/part-1/chapter-004-spec.md` | `e7ed9acdb417d1ce20cb083e7862dd1b9b459c81` | 1–120, 121–240, 241–360, 361–480, 481–600, 601–720, 721–840, 841–960, 961–988 | Diff + scan; targeted semantic review |
| `.claude/story-memory/phase-section-part-chapter-area-specs/phase-1/section-1/part-1/part-1-spec.md` | `740e5d96635135b6a9f4fe3230f9d16e532bb2db` | 12–24, 31–150, 151–176, 246–252 | Header, chapter-list scan and closing block |
| `.claude/story-memory/phase-section-part-chapter-area-specs/phase-1/section-1/section-1-spec.md` | `088a8ee50d55b49aea54a5d949fae38eee1b05a1` | 51–135 | Plan-list heading scan |
| `.claude/story-memory/session-log/2026-12-24_create-chapter_1.1.1.004.md` | `8ba4f6b1da79474e71454691924b73f254518b99` | 1–10 | Direct, complete |
| `.claude/story-memory/verified-reads/ch004/gate1-check20-1-report.md` | `6aa08503101ec8519c39ab08bf818849e981f700` | 1–109 | Reviewer evidence + exact string comparison |
| `.claude/story-memory/verified-reads/ch004/gate1-check20-1-rerun-report.md` | `43cfdb293f50329b0d8814ec85ddc381a493ab06` | 1–49 | Reviewer evidence + exact string comparison |
| `.claude/tools/area_docx_creator.py` | `14f09b147c398167fa20816759b3659f7b579cd6` | 103–115, 140, 150–154, 272, 608 | Unchanged helper; in-memory execution, entry points located |
| `.claude/tools/area_md_creator.py` | `ea0b20f5b2dcd3fa857c2737a7479b77f91e4488` | 71–74, 93 | Unchanged helper loaded with builder |
| `.claude/tools/chapter_builder.py` | `0523267432ed2d470bd067578e9aa0f4fdd3dcff` | 80–117, 486–539, 638–757, 758–788 | In-memory execution; routines inspected |
| `AGENTS.md` | `14c59069da20fabcf4964716e833bca97cd470a5` | 1–28 | Direct, complete |
| `canon-graph/report.json` | `530571a61a9547b55c15c506ded6a40d96ed2334` | 1–45, 42–59 | Targeted |
| `canon-graph/unresolved.tsv` | `2b1912e645641e006eb9885d83323fa105c8b847` | 1–2 | Direct, complete |
| `projects/novel-starward-saga/phase-1/section-1/part-1/Chapter 003 - The Lone Banner.md` | `3ef70ff9bef3b82625c6cb7acecbf3f5995261eb` | 240, 346, 398, 404, 414, 428, 452–460 | Targeted carry-in and prior first-use search |
| `projects/novel-starward-saga/phase-1/section-1/part-1/Chapter 004 - The Measure of a Gift.docx` | `4ff0863267ef17b43216e324229ade2db7e23fcd` | paragraphs 1–120, 121–240, 241–289 | Full extraction / parity |
| `projects/novel-starward-saga/phase-1/section-1/part-1/Chapter 004 - The Measure of a Gift.md` | `4e5889e453d20532dbda6b8cbe47f67d16d84f27` | 1–78, 79–179, 180–226, 227–289, 290–315, 316–342, 343–429, 430–519, 520–584 | Direct, complete |

Base reference: `08258bb:.claude/story-memory/phase-section-part-chapter-area-specs/phase-1/section-1/part-1/chapter-004-spec.md` (blob `7095b6a71b25133b12b5ccf0105f8decc5445bd2`), L22–23 and pre-write named debut list at L48, plus deleted/changed diff sides.

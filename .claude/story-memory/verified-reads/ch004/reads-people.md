# Chapter 004 (1.1.1.004) — People grounding lane (read-only)

Repo `jpdash-creator/saga-repo`, `main` at `cc9164a250e2aaf9429ff30899a15d8d5a953964`. Pre-draft grounding only; this is not Gate 1 or Gate 2.

## Status: READY (People lane)

No People-lane blocker to Step 0. Two Step 0 items remain (below). One tooling issue outside the lane would stop `/create-chapter` on this machine (finding 2).

**Nine pupil names: AUTHOR-APPROVED** (author message in this session, attached `pupil-name-screen.md`).

| Screen label | Approved name |
|---|---|
| Older pupil, front 1 / front 2 | Hedran Wrenstave / Almet Drayfen |
| Older pupil, rear 1 / 2 / 3 | Ostrel Ternlow / Jorven Bramfold / Audren Fenbuck |
| Bench girl in front who bound her grip | Isbet Holtwick |
| Restless boy on Varya's other side | Noll Tallowby |
| Quiet girl watching the ring | Lisset Wainsedge |
| Girl with the too-long wooden sword | Brina Cobblett |

- Screen limits: labels map to existing roles only; no biography, new fighting order or new pronouns; front/rear are starting places; no ledger entry until the Chapter is written. So: **no first-use facts and no Tier D rows now**.
- **Withdrawn names, kept separate** (`_tier-d.md` L11): Petroc Curnow, Brea Lawry, Ned Bolitho, Tamar Hendra, Mabyn Tippett, Silas Uren, Colan Rundle, Loveday Rowse, Dewi Moyle, Wynne Opie, Jenkin Lanyon, Eira Sleeman, Arthen Carne. None shares a given name or surname with the nine. The screen said this list was absent; it is in the repo, so that caveat is closed.
- `git grep -w` for all 18 name parts at cc9164a (graph excluded): 0 hits.
- **Four roles still have no approved name:** the boy beside Aegon, the boy on the next bench, Kerra's opponent (heavier pupil), Bennet's opponent (second pupil). The 2026-12-24 ruling asks for nine only (spec 971). They can stay unnamed; an unnamed speaker needs no row (Part 19 Rule 19.9.1.3).

## Findings

Type: F = confirmed fact, R = interpretive risk, M = missing evidence.

| # | Area / seam | Type | Finding |
|---|---|---|---|
| 1 | All | M | `/home/ubuntu/ch004-build/` does not exist, so `plan-mode.md` was **not reviewed**. No `plan-mode*.md` was found under `/home/ubuntu`. The name screen was read from the attachment path only. |
| 2 | Pre-build | F | `python .claude/tools/chapter_builder.py check --deps` prints `python-docx is NOT installed. Install it with:  pip install "python-docx>=1.1.0"`. That is create-chapter precondition 4, a stop. Not installed by this lane. |
| 3 | A01–A06 | F | Chain and preconditions otherwise look met: Section v1.10, Part v1.11 and Chapter v1.1 CONFIRMED; 0/6 written; "Full review passed" note (spec 962); no Chapter 004 files; Chapter 003 file present. |
| 4 | A06, Level Table | F | Spec line 75 says route decisions for individual rows of the named pupils are **pending**. The name approval does not settle them (Step 0 Q2). |
| 5 | A01–A06 | R | Every present child must show a registered age anchor in that Area or Check #20 element 20-11 FAILs (spec 117–118; Rule 39.34.1.1). Named Tier D children need 3 or more `L30-ANCHOR` codes in their row's code, picked by the drafter. The drafter names in an Area only those it gives an anchor. Watch Yun reading names aloud in A06. |
| 6 | A02–A06 | R | Tier D may not drive a beat unflagged (Rule 19.1.2.4). The five older pupils fight a bout (A05), and bench pupils tear a strip, ask questions and answer Aegon. The spec plans these as "no consequential act"; Gate 1 must flag anything more. Do not promote. |
| 7 | A01 | F | Valia's element 7 is no longer deferred: the ledger records `[EVOLVE]` (2026-10-21). Spec lines 782 and 929 still list it as `[DEFER]`. The ledger governs (spec: "the ledger stands"). Only menu items 5 and 8 remain deferred. |
| 8 | A01–A06 | F | Older spec notes order full sentences and no contractions. The 2026-12-15 amendment replaces them (spec 973): speech may contract and break off; narration never contracts. |
| 9 | All | F | Spec audit note (line 941, 2026-12-11) says "no Mention is asked". The header Level Table later records author-approved Mentions (spec 949, 972). The Level Table governs. |
| 10 | A05 | F | One audit note (spec 920) speaks of re-aiming Varya's `-06`; the A05 Area block plans `-04` (with Aegon -06, Max -08, Kerra -03, Bennet -02). The Area block governs. |
| 11 | A02 | R | Yun's ledger says no sense-habit is registrable (`L24-SENSE-01`). The spec's soul sense in the opening paragraph is the world's Ruler range, not a habit. Render it as that and coin no habit. |
| 12 | A06 | R | Yun's `L10-PRAISE-99` (praise in private, never before the cohort) and her `L14-FORBIDDEN` (no pupil hears her reading of another) both bear on a group teaching beat that ends on a question to Varya. |
| 13 | A02 | R | Kellan never touches students (`L01-TOUCH-99`, 11.4a row 4) and has no word in the spec. No hand on a shoulder, no corrected wrist. His succession `[ASK]` and author lock 9 are held: do not raise. |
| 14 | A03–A05 | R | Max: the voice record covers the practice floor (plus a Hall 5 extension for Chapter 007). His affinity type (Swords) and unspent reach stay off the page ("type not shown", spec 869; bout ends a draw without spending reach). Plan line "asks the judge to rule" must fit the confirmed draw by Yun's raised hand. |
| 15 | A04 | F | Bennet's Echo (level 3) is author-set, unspent, **not stated** (spec 967); type unset. The Echo-or-below choice is for the second pupil only. |
| 16 | A05 | F | LINK-PRIOR and LINK-STEP are approved for the Tier D roles using `MAN-INT-STS-001` (spec 970). Invent no kit or mastery values. |
| 17 | A06 | F | Varya stays among the five smallest; her released grip problem is not restored (spec 965). The later forecast pay-offs lapsed (spec 966). |
| 18 | Ledger currency (not blocking) | R | Possible stale lines, none checked further: Aegon L6 "First On-Page Appearance: Not yet established"; Varya sections 10/13 stop at 001; Max L54 says no affinity type although SWD was set; Kellan `L32-TYPE-01` still says "author confirms". |

## Step 0 questions

Only open items. Deferred spec notes (778–785) are either settled or wait for their Gate 1; none needs a Step 0 people question.

**Q1. Build plan (required by `/create-chapter` Step 0).** Proceed with the plan the command shows?
- **A (recommended):** Show a fresh plan from the confirmed v1.1 spec (six Areas, scenes S11 and S12, 3,000 target and 2,160 cap per Area, Chapter 9,900–12,960) and answer `Proceed`.
- B: Correct it (a spec change goes to `/chapter-spec` revise).
- C: Cancel; nothing changes.

The proposed `plan-mode.md` was missing, so I make no recommendation on its content.

**Q2. How should the Level Table treat the nine now-named pupils (spec line 75)?**
- **A (recommended):** Keep the grouped plan. The five older pupils' level is shown once, as a group, in A05 (no individual repeat). The four bench peers are unawakened: not mentioned. Matches the grouped recommendations the author already approved.
- B: Give some pupils individual level mentions (adds level text; spec change).
- C: Skip. The spec's current wording stands and the lines stay marked pending.

Not asked (no author choice needed): the four unnamed roles; anything on Kellan's held items; wound cause; instructor/elder forms. An unregistered address form is asked only if a draft reaches one.

## Level Table against last shown and route

| Person | Level (ledger) | Table decision | Route / check |
|---|---|---|---|
| Varya, Aegon | Mortal Tier 1, Unawakened | Not mentioned | Read as absence |
| Valia | Ruler L1 Mid | Not mentioned | Known by office; no restatement |
| Ansel Roke | Warrior L1 Mid (shown Ch003 A01) | Not mentioned | Unchanged; do not infer a change |
| Berta Thaxter | Champion L8 Mid (never shown) | Once, A01 | Audible ward cue Varya hears; not Berta's own report |
| Ida Norcott | Warrior L2 Mid | Once, A01 | Audible individual cue, not the junior range |
| Rafe Ingram | none recorded | Not mentioned | — |
| Hobb Marlow | Unawakened | Not mentioned | — |
| Emmet Wicker | Unawakened | Once only if named | Naming not required |
| Jessa Lowe / Gareth Sefton | Senior L6 / L7 High | Not mentioned | Optional presence only |
| Yun Ashvale | Ruler L2 Low (Ch003 A05) | Not mentioned | Valia felt it in Ch003; do not repeat |
| Kellan Rothe | Ruler L1 High | Once, A02 | Yun's known fact, not sensing (he holds qi in) |
| Kerra Tonkin | Mortal Tier 1, Blood | Once, A03 | Salute |
| Bennet Kestle | Senior L1 Mid | Once, A04 | Paired reveal; affinity off page |
| Max Pryce | Senior L3 High | Once, A05 | First exchange; affinity type off page |
| Five older pupils | Senior L2 High | row pending (Q2) | Spec plans "the five once", A05 |
| Four named bench peers | Unawakened, age 8 | row pending (Q2) | Read as absence |

Sensing: Warrior and above use soul sense; Senior and below only felt pressure at arm's length. Varya senses nothing, so every ward and floor cue must be something she sees or hears. Yun's opening paragraph stays in Yun's head: nothing in it becomes Varya's knowledge.

## POV, character, voice and Check #21 matrix

Check #21: the author is asked for heroes and Tier A/B; the checker decides Tier C/D, except departures from a recorded voice.

| Person (first Area here) | POV | Voice / address | Signatures, anchors, owed beats | Check #21 watch |
|---|---|---|---|---|
| Varya (A01) | All six (after Yun's opening in A02) | Fast, blunt, attacks the hedge; contracts when excited or with Aegon, full words when testing, ashamed or before elders. "Healer Thaxter" / "Healer Norcott"; "Mother" | `L06-INFO-01`, `L01-HANDS-06`, `L29-TOLER-02`, `L08-REFLEX-08`; anchors A01 -10, A02 -04, A03 -04, A04 -10, A05 -04, A06 -03. First payment `L36-COST-09` in A06 | **CAT-5 flag is closed** (`[KEEP PROFILE]` 2026-10-18). Separate and open: the costly-behavior first payment (A06). Voice Register and address items deferred; spec 781 raises the enquiry at her first speech (A01). Her dream is never named |
| Aegon (A01) | No | Short, unhedged, interrupts, literal, tries or races; jokes when ashamed | A01 `L01-BREATH-08`, `L01-STILL-02`; A02 `STILL-02`, `L13-LOYAL-01`, `L02-LEAD-04`; anchors -09, -06, -06, -11, -06, -09 (A01–A06). Arc cells settled in the spec, written at Gate 2 | Flagged items at first acting Area (A01). Two ledger notes look open with no log ruling: element 8 drop-depth proposal (L130) and the question habit, menu item 4 (L141), live in A04/A05. Stopped foot = `[KEEP PROFILE]` |
| Valia (A01 only) | No | Calm hosting voice, body before business, history first, warm under fear. "Ansel"; "Berta"; Roke says "Madam" | `L06-DILEM-04`, `L01-TOUCH-99`, `L24-AFFIN-99`, `L03-ONSET-05`, `L12-GIFT-99`, cost `L36-COST-99`. Practised Hand fails to hold, then ***Resolute Mending*** (not yet shown on page). Healers give no verdict until they hold one | Menu items 5 and 8 **only if the draft engages them**; element 7 see finding 7 |
| Ansel Roke (A01) | No | Plain, counting; "Madam" | `L08-REFLEX-10`; L10 and L03 open. One question about the road; bedridden after. Wound cause held | Tier C, checker decides. His forms to carters are open-author; not expected here |
| Berta, Ida (A01) | No | Ward forms: "Princess Varya", "Prince Aegon", "Madam"/"Healer Prime", "Captain Roke" | Tier D rows exist. Berta visibly reacts to Valia's qi spend | Departures from voice only |
| Yun (A02 opening) | A02 first paragraph (about 150 words) | Describes what will happen, never forbids; unhurried; names people; one question ends a teaching beat. Pupils say "Teacher"; "Grandmaster" allowed | `L02-PEOPLE-99`, `L07-COUNT-99`, `L01-STILL-99` (A02); `L06-MEM-99`, `L10-REFUSE-99`, `L06-HORIZON-99` (A06, "Pupils" and foundation image, anchor 2) | **Question habit closed** (`[KEEP PROFILE]`). Seam-target question is marked live at Check #21; drop-depth and two-vocabulary proposals still flagged. Teaching beat ends on one question to Varya, no "not yet" |
| Kellan (A02) | No | Silent here | `L23-ROUTINE-01`, `L15-ROOM-99` (passes through, yard carries on) | **First Area.** Flagged voice items 2, 4, 7, 8, 9, `L24-SESSION-99` and 11.6 rows rise at A02 Gate 1. Held: succession `[ASK]`, lock 9. Do not answer |
| Kerra (A02 named; on page A03) | No | Cheerful, quick; gives the first "not yet" | `L08-REFLEX-03` (to the wrist first); anchors -03, -07; L01, L10, L03 **due by A03**, L29 by A04 (set from prose at Gate 2) | **First Area A03.** Derived values flagged for next Check #21 |
| Bennet (A02 named; on page A04) | No | Courteous, exact; waits out a sentence. Aegon asks about the first thread of qi in A04; Kerra or Bennet adds a line in A05 | `L08-REFLEX-02`, `L29-WAIT-04`; anchors -02, -03 (registered -11 not planned); L01, L10, L03 **due by A04** | **First Area A04.** Derived values flagged |
| Max (A02 named; speaks A03; fights A05) | No | Rolling talk that breaks into scraps; plain sword words; contracts freely | A03 `L01-HANDS-04`, `L29-WAIT-05`, `L29-WATCH-02`, `L29-SILENCE-01`; A05 per spec; anchors -02 (A03), -06 (A04), -08 (A05), -02 (A06) | **First Area A03.** All flagged derived lines are raised once there (side index line 219). Watch reach restraint (`COST-04`, not yet paid), `CONTRA-04`, `CONTRA-08` |
| Tier D children (A02) | No | Speak as children | Anchors picked by drafter (finding 5) | Voice departures only |

Address on the floor: by name, no princess or prince title; pupils call an instructor "Teacher" (2026-10-20). How far "no title" reaches office words is still open-author in the yard file; the spec allows "Grandmaster" and keeps "Headmaster" to narration and staff. Grade words are never vocatives. Coin nothing.

## Draft-dependent items

**Gate 1**
1. Varya's Voice Register/address enquiry at first speech (A01); first cost payment (A06).
2. Aegon's flagged items (A01); element 8 and question habit.
3. Valia menu items 5 and 8, only if engaged.
4. Kellan's flags (A02); Kerra (A03), Bennet (A04) derived values; Max flagged lines (A03).
5. Yun seam and proposals if engaged; A06 praise and reading-privacy risk.
6. Check #20: anchors for every present child; Signatures and waiting beats; no registration named in prose.
7. Tier D consequence flags; Level Once; voice kept apart between speakers.
8. Plain-language check: speech may contract, narration not; a special word such as *First Grip* gets a plain picture at first use.
9. Name lookups for any new name (`manual_ledger_query.py find-name`), including the nine.

**Gate 2**
1. Tier D rows only for people actually named on page, drawn from the prose, with codes (and child anchors). Current Condition lines updated.
2. Fill open L01/L10/L03/L29 values for Kerra and Bennet from what the page shows.
3. Aegon's five arc cells; first-appearance and current-condition updates for Yun, Kellan, Max, Valia, Roke.
4. Record *Resolute Mending* first use and other moves; Area 05 link ruling.
5. Any `[EVOLVE]` / `[PROVISIONAL]` rulings.

## Held or settled (not reopened)
Wound cause; raid never reaches the children; Varya's dream; Aegon's heritage; Valia's Great Work; Kellan lock 9 and succession; instructor and elder forms; circuit order; Aster House siting and fees; Yun kit lines; First Grip forecast; Bennet affinity; nine names.

## Graph lookups
`Graph lookups:` `/create-chapter` (commands); Yun Ashvale, Kellan Rothe, Max Pryce, Kerra Tonkin, Bennet Kestle, Ansel Roke, Berta Thaxter, Ida Norcott, Rafe Ingram, Hobb Marlow, Emmet Wicker, Jessa Lowe, Gareth Sefton, Valia, Varya, Aegon (names); Part 19, Part 29, Part 39 (parts); guardrail-plain-language, guardrail-behavioral-authenticity (files); CMV-ADV-HEA-001-07, CMAN-ADV-HEA-001 (ids). `1.1.1.004`, `B39-L10-PRAISE-99`, `L14-FORBIDDEN` and `MAN-INT-STS-003` were also searched and showed no lookup hits. No result rests on the graph.

## Source map
All read directly in this session at cc9164a. No cached read is claimed as reuse. "Routed" means only the listed lines or rules; the rest is **unread**. SM = `.claude/story-memory/`, SP = `SM/phase-section-part-chapter-area-specs/`, C1 = `SP/phase-1/section-1/part-1/`.

| Path | Blob | Lines read | Coverage | Used for / provenance |
|---|---|---|---|---|
| C1`chapter-004-spec.md` | 7095b6a71b25133b12b5ccf0105f8decc5445bd2 | 1–977 | full, complete | Plan; rulings to 2026-12-24 |
| C1`part-1-spec.md` | 740e5d96635135b6a9f4fe3230f9d16e532bb2db | 12–26, 246–251 | scoped, partial (long lines clipped near 500 chars) | Window, carry-in |
| SP`_index.md` | 694eb2948f15aa17c62e51845fca482ac2ea3cb0 | 94, 100, 109–110 | scoped (lines clipped at 450) | Chain status |
| SM`ledger-worlds-calendar/_index.md` | df0767c127dd2067695410b44e6469706a063566 | 60–66 | scoped (line 62 clipped) | Ch003 on 1247.1.2; clock Day 3 |
| `projects/novel-starward-saga/phase-1/section-1/part-1/Chapter 003 - The Lone Banner.md` | 3ef70ff9bef3b82625c6cb7acecbf3f5995261eb | 316–460 | scoped, complete | Forecast (360–368), ward report (404, 428), departure (456–460) |
| SM`ledger-character-hero/valia.md` | 835381c7bcf113b74ee73ff8363bbd24d34d3f54 | 1–1237 | full, complete | Voice, kit, flags; evolutions to 2026-12-24 |
| SM`ledger-character-hero/varya.md` | e775fcd6a3b01e9f954bab6ec1a276012be17ebf | 1–1145 | full, complete | CAT-5 closed (L444); costs; entries 2026-10-21 |
| SM`ledger-character-hero/aegon.md` | 97fb25e6857d09802819957d9c4a177aa1bdabb1 | 1–1204 | full, complete | Flags L130, L141; L1154 ruling 2026-10-18 |
| SM`ledger-character-side/yun-ashvale.md` | 4c19e5d412ceb048380d4a7a1ccd40e73ed6eac4 | 1–1000 | full, complete | Ch003; rulings 2026-10-17/18 |
| SM`ledger-character-side/kellan-rothe.md` | b3df4cc416f7ef3b38bdd7c2ebdad86a22a1c007 | 1–1114 | full, complete | Held items; 2026-12-15 voice |
| SM`ledger-character-side/max-pryce.md` | 3ebde7de87a0b7123b456cdd1e8a12b8d3e4c499 | 1–495 | full, complete | 2026-10-17 interview; 10-18, 10-20, 12-15 |
| SM`ledger-character-side/_index.md` | aa8b046d481a3b675031931be1ef915fd16f934d | 139–232 (chunked), 275–282, 360–363 | scoped | Roke, Kerra, Bennet full inline; pending table |
| SM`ledger-character-side/_tier-d.md` | c3fc64dc60045ada2827c3e8e0060e8fab795737 | 1–20, 40–48, 55–64, 103–104, 140–165, 200–204 | scoped | Rows, withdrawn names |
| `.claude/commands/create-chapter.md` | e18676c3246097e168aad8c2f663072746988562 | 38–105, 118–268 (some long lines clipped) | scoped | Preconditions, Plan Mode, Steps 0–2 |
| `.claude/guardrails/audit/guardrail-forced-read-discipline.md` | fe0d6b1efb6bab0a7698729110a15d5de11aaa38 | 1–217 | full | Reuse, escalation |
| `.claude/guardrails/quality/guardrail-behavioral-authenticity.md` | a5338a66c40b4ab5c0b60ab5cd6f1005c3a24585 | 1–176 | full | Checks #20/#21 |
| `.claude/guardrails/quality/guardrail-plain-language.md` | b44d9e98780dc7e22b0dbb74f43410acc2fe94ec | 1–407 | full | Check #22 |
| `.claude/guardrails/tools/guardrail-canon-graph.md` | 5cdecc9db05727af2507ce2f9debec3a82339fa6 | 1–102 | full | Routing |
| `.claude/skills/character-side-character-law/SKILL.md` | 5469aa0d69a2a62df9ef0330ad219b9b75f5ee0e | Rules 19.1.2.3–.7, 19.9.1.3 (matched lines) | routed, partial | Tier D |
| `.claude/skills/character-behavioral-synthesis-law/SKILL.md` | 9b68a2c20a863d19185f9e8f1aa8546f1ebe5c7b | Rules 39.4.3.1, .1a, 39.34.1.1 | routed, partial | Registration, child anchors |
| `.claude/skills/narration-dialogue-and-social-interaction-law/SKILL.md` | fccf3ebc4673c7d9d5f36a37bc479cb2eb970ebc | Rules 29.2.1.1c, 29.2.1.7, 29.2.3.1, 29.4.4.1/.3/.4/.6 (opening text) | routed, partial | Speech |
| SM`ledger-people-society-faction/nine-halls.md` | 0ecf4533e2c406508b4f68e61b2dccfaf9568adb | matched header lines only | routed, partial | Amendments |
| SM`ledger-worlds-location/sapphire-ascent-foundation-yard.md` | 930759bdbb0ce470bf8f84a6dd2ec678b3a035c1 | matched lines 3–115 | routed, partial | Floor address |
| `AGENTS.md` | 14c59069da20fabcf4964716e833bca97cd470a5 | 1–28 | full (session rule) | Graph rule |
| Attached `pupil-name-screen.md` (outside repo) | — | full | — | Names, limits; approval this session |

**Cache check:** the repo `verified-reads` batches hold no eligible current-blob record for the people files, except one routed `_index.md` range (ch002 create, Gate 2); Chapter 003 matches only as evidence-only. Bot memory copies were listed, not opened or used.

**Not checked:** `plan-mode.md` (missing); Part 29 Area 16 (address) as skill text; Part 19 and Part 39 beyond the rules above; `aster-house.md`; kit CSVs, Manual Ledger and named-move rows (move names come from the spec and person ledgers); Section Spec (not opened, as instructed); canon changes since the 2026-12-24 confirmation (git history not run; the clone is shallow).

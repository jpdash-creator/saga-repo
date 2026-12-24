# Starward Saga — Chapter 004 Gate 1 evidence lane

**Verdict: HOLD.** The scoped governing skill reads are complete, but this report does not certify the other lanes’ whole profiles or the draft-time Tier D handoff. The targeted rerun’s Check #18 result and closed author rulings stand. Do not proceed to Gate 2 on this report.

## Pin and attachment verification

- Repository: `jpdash-creator/saga-repo`. Audit commit: `cc9164a250e2aaf9429ff30899a15d8d5a953964`. Checked-out HEAD and current `origin/main`: `08258bbe82d08d13066566bca68c4bae1fceb06f`, not the audit pin. All source IDs and reads use `git rev-parse cc9164a:<path>` and `git show cc9164a:<path>`.
- Chapter attachment: `chapter-004-gate1-fix.md`, blob `fe17228ac7f597b0dfb61c95c3c9070eb4406bb4`, **COMPLETE**, 1–105, 106–225, 226–313, 314–405, 406–495, 496–575 (clipped passages reread). Targeted rerun attachment: `ch004-gate1-targeted-rerun-report.md`, blob `59fe3f98525464529ee836bac23164511426a13f`; source-map sections and dispositions carried forward where labeled below.
- Repository worktree unchanged. No commit, PR, or Gate 2 action.
- **COMPLETE** means complete for the stated scope, not that a scoped source was read in full. Carried-forward evidence from the targeted rerun is not a new read. Uncertified excerpts and routing do not count as full semantic reads. Intervals are inclusive.

## Graph lookups and chapter inventory

`canon-graph/lookup/parts.tsv` (`8fb1d442927f8123dbe996e94f4a6f5f9e32a224`), **COMPLETE** for exact defining rows: Part 2 at 4864; 3 at 12141; 6 at 21886; 28 at 9735; 29 at 10737; 38 at 16624; 39 at 18262; 42 at 20063; 44 at 20571; 45 at 20676. Defining paths are in the skills table. The name search in `canon-graph/lookup/names.tsv` (`fdcd0e833e74f40d44f1e13d90c656f0ae5ee4da`) routed the ward and Academy names, First Grip and the chapter moves; **NOT COMPLETE** as an exact-range certificate (matching graph line numbers were not retained). The graph is not canon. The pinned `.claude/canon-manifest/skill-index.json` (`077a29c05f63cfd135ee057038e1b5fdc97bc2b6`) is **COMPLETE** for routing the matching parsed manifest records: 2–623, 624–3157, 5028–6933, 77815–80611, 80612–82671, 94025–96511, 96512–104605, 109753–113685, 114453–115880, 115881–117340, respectively. This denotes parsed metadata only, not a whole-file read. Skill boundaries come from Area counts and headings in the pinned sources.

| Area | Entities, objects and beats routed |
|---|---|
| 01, 1–100 | Day 2 at 3. Rafe Ingram, Varya, Aegon, Valia, teacher and crate carriers at 5–13; boy with cloth, passerby, crossing, Aster House and lower-road casualties at 15–31; Hobb Marlow, fourth-wagon driver, mine clerk, caller, Berta Thaxter, senior/junior healers, Ansel Roke and Ida Norcott at 39–65; bedside healer, cup, dressing, linen, case and treatment at 53–91; First Grip at 95. |
| 02, 101–190 | Day 8 at 105. Yun Ashvale, Head Elder Kellan Rothe, Academy and Nine Halls at 107–115; rack keeper, sleeves, practice swords, benches, six peers, intake and older pupils at 113–137; Max Pryce, Kerra Tonkin and Bennet Kestle at 139; Valia, Berta and the children's fathers referenced at 153–179. |
| 03, 191–304 | Kerra, heavier pupil, yard keeper, judge Yun, Varya, Aegon, Max, spectators and bench pupils; packed earth and white edge at 193–205; wrist, yield and incoming girl at 275–303. |
| 04, 305–390 | Bennet, unnamed opponent, keeper, Yun, Kerra, children, rail pupils and incoming five at 307–389; worn grip cord at 313 and fatigue/first thread at 371–381. |
| 05, 391–498 | Max, Yun, keeper, five challengers, bench pupils and rail spectators; Hedran named at 403, other given names in 393–481; wooden weapons and sheath at 393–419; bruised wrist, disarmed pupil, sleeve brush, draw at 471–495. |
| 06, 499–575 | Yun, Max and five challengers (full names at 505); Varya, Aegon, Kerra, Bennet, keeper, pupils, remembered doorstep laborer, next pair; Isbet, Noll, Lisset and Brina at 539–551. |

**22 distinct named moves:** Practised Hand (57), Resolute Mending (61), Hard Quillon (213, 265), Leafdash and Foiblestay (219), Tanghusk (223), Leafhop and Firm Glissade (265), Midrib Stay (297), Midribstrike and Tight Quillon (321; Tight Quillon again at 439), Leaf Pace and Blunt Envelop (327; Leaf Pace again at 425), Ricasso Note and Foiblelid (355), Fuller Scorer (415), Coasting Feint (417), Resolute Foible and Binding Riposte (425), Scudding Crossbar and Viselike Pommel (457), Quillon Barrier (479). No separately titled manual appears in the prose.

## Lanes (a) and (b): owner, shared registries and Manual Ledger

Paths in this table are relative to the exact prefix `.claude/story-memory/`.

| Path | Pinned blob | Exact read ranges | Status and comparison |
|---|---|---|---|
| ledger-people-society-faction/azure-sky-kingdom-state.md | 470cf26be6017da13bddad46848c021cb2ddc575 | 1–110, 111–200, 201–246, 247–280, 281–310, 311–365, 366–419, 420–461, 462–479, 480–524, 525–554, 555–584, 585–618, 619–646, 647–680, 681–714, 715–739 | **COMPLETE** whole. No conflicts: Valia leads Aster House as Healer Prime, not under a Great Officer; working addresses and rank fit 7, 19, 29–35, 43, 51–65, 71–89, 107–115. The prose settles no open court form. |
| ledger-character-side/_index.md | aa8b046d481a3b675031931be1ef915fd16f934d | 9, 43, 63, 65, 77, 81, 114, 125, 127, 148, 151–152, 159, 162–163, 177, 181, 185–191, 207, 216, 219, 224–225, 258, 269, 271, 277, 279–280, 282, 286, 333, 346, 348, 360, 362–363 | **COMPLETE** matching blocks. No conflicts: Roke 47–81; Kerra 199–205, 275–297, 313, 467, 559; Bennet 311, 359–379, 567; office and level cues 107–115, 417. |
| ledger-character-side/_tier-d.md | c3fc64dc60045ada2827c3e8e0060e8fab795737 | 11, 42–48, 56–71, 105, 141–148, 155–170, 203–209, 225, 241, 243 | **NOT COMPLETE**: existing matches read; nine exact-name records absent. Stale Ida staging, see findings. Hobb, Emmet and Perrin route to 39–43; Berta, Ida and Rafe to 5–9, 41–65. Jago is the ledger's rack keeper; chapter does not identify him by name. |
| ledger-worlds-location/_index.md | 7957ff64adab051ff0b672191ceb61388ed42a0e | 8, 43–44, 69–74, 84–94, 98–108, 124, 134–136, 139, 148, 215–216, 250–253 | **COMPLETE** matching blocks. No conflicts: road/hospital at 17–27, 39–43; Academy and yard at 107–127, 193–195. No open hospital site fixed. |
| ledger-worlds-calendar/_index.md | df0767c127dd2067695410b44e6469706a063566 | 50–127, 174–252 | **COMPLETE** matching blocks. No conflicts: Nuvil Day 2 (3), Orvil Day 8 (105); Day 2 return does not roll back the stored Day 3 clock. |
| ledger-named-items/_index.md | df761ad53274c87e9b0804ec2fdfbd126edaa8ca | 121–143 | **COMPLETE** matching rows. No conflicts: First Grip at 95, 117–127, 539–541; Brightwater Wash looked up but not named. |
| ledger-named-moves/_index.md | 7a785cf168a78d9c1368783c06b6c56af6e4265b | 85, 100–120, 157–159 | **COMPLETE** matching rows. No conflicts in names or pointers; pre-Gate-2 first-use fields do not establish a defect. |
| ledger-manuals/moves/basic/STS.csv | dead12e57b7dc1fbf1b26f024a91a5f9e6a05da9 | 1–7, 24, 26, 28, 44–49 | **COMPLETE** matches. See 219 and 223 below. |
| ledger-manuals/manuals/basic/STS.csv | 3309f7cde395a0cc19a16ed390013bcbb96eb2bc | 1–2, 5, 8 | **COMPLETE** matches. No conflicts: Blood-stage stamina and Senior qi styles clear relevant floors. |
| ledger-manuals/moves/intermediate/STS.csv | 9da0fd49093a8296e70e17b1f8478c18803d3f21 | 1–3, 5, 7, 15, 18, 22 | **COMPLETE** matches. No conflicts at 415–417, 425, 457, 479. |
| ledger-manuals/manuals/intermediate/STS.csv | 5499af9b9596590ed985cd23a9fb60b22aef2cc7 | 1–2, 4 | **COMPLETE** matches. No conflicts: level floors met (407, 417); links are not scene-order requirements. |
| ledger-manuals/cultivation/moves/advanced/HEA.csv | ba5a11247c209da252d29be85bfcbf314238bfc5 | 1, 8, 46 | **COMPLETE** matches. No conflicts: Basic Practised Hand fails to hold (57–59); Advanced Resolute Mending holds through 69. |
| ledger-manuals/cultivation/manuals/advanced/HEA.csv | 45786b791d6c992a4de31c7a09029b23a47d8dfa | 1–2, 7 | **COMPLETE** matches. No conflicts in parent routes. |
| ledger-manuals/cultivation/kits.csv | db10dfc0297e7df1fea5cb1f6937cc50bfd58779 | 1–4 | **COMPLETE** matches. No conflicts in Valia’s move access and study prerequisites. |
| ledger-manuals/cultivation/kingdoms/azorion.csv | e354421ba2d6b85beba11890c7560f5e7c1f68e0 | 1, 460, 478, 483 | **COMPLETE** matches. No conflicts in Academy and Skysworn copy routes. |
| ledger-manuals/cultivation/manuals/basic/HEA.csv | 6cb50df439bfea2e09077df711fc365ef96dae46 | 1–2 | **COMPLETE** matches. No conflicts: The Healer's First Primer is a prerequisite, not named on-page. |
| ledger-manuals/cultivation/moves/basic/HEA.csv | a74a899a6dd66101d44768a8c59edc6165377b50 | 1, 6 | **COMPLETE** matches. No conflicts: Cupped Veil is not a Chapter 004 move. |
| ledger-manuals/character-kits.csv | 02c1aeaed49dc75c80ff14262e4e1f4e186b5f4c | 1, 35–36 | **COMPLETE** matches. No conflicts: Max’s two kit entries route Leaf Pace and binding moves at 417, 425, 479. |
| ledger-manuals/characters.csv | 966eb6f570fdbbc3ba3f16891075edeb0e7d3b6a | 1, 22 | **COMPLETE** matches. No conflicts: Max at 417 matches, with no affinity reach spent. |
| ledger-manuals/kingdoms/azorion.csv | 6034ba2ac345524b505ee0b6328692d0ec3701d7 | 1, 1368, 1371, 1374, 2610, 2612 | **COMPLETE** matches. No conflicts in copy/stock routes. |
| ledger-manuals/eligibility-rules.md | c416bc5be06ac61a713f860b86b264be203ce55b | 1–60 | **COMPLETE**, prior report. E3 does not impose a move order. |

## Lane (c): guardrails and skills

| Path | Pinned blob | Exact inclusive scope | Status and comparison |
|---|---|---|---|
| .claude/guardrails/audit/guardrail-audit-gate-law.md | 4ca81a6fb1cf37572797e6ad12b1b8dbde66419e | 1–415 | **COMPLETE** (Step 3). Coverage, correction and Gate 1/Gate 2 sequencing are process rules; no new seam or marker conflict. |
| .claude/guardrails/quality/guardrail-plain-language.md | b44d9e98780dc7e22b0dbb74f43410acc2fe94ec | 1–407 | **COMPLETE** (Step 3). See 379, 491 below; scan found no em-dashes, listed slang or apparent narration contractions. |
| .claude/guardrails/audit/guardrail-forced-read-discipline.md | fe0d6b1efb6bab0a7698729110a15d5de11aaa38 | 1–217 | **COMPLETE**, prior report. Routing is distinct from reading. |
| .claude/guardrails/ledger/guardrail-story-spec-law.md | 155fafec287f08dcbc1336675ca3894f26d60c09 | 1–70 | **COMPLETE**, prior report. Chapter Spec does not own established facts. |
| .claude/guardrails/quality/guardrail-level-once.md | 93ee92e2e64e32e60064e6a7f9534284ec684205 | 1–29 | **COMPLETE**, prior report. Level cues in 41, 63, 107, 199, 311, 407, 417. |
| .claude/guardrails/authority/guardrail-consolidated-skill-reading.md | 6238f20557b5491c2763729b1654e61e094bd20a | 1–86 | **COMPLETE**, prior report. One tracked skill per Part. |
| .claude/guardrails/quality/guardrail-battle-plausibility.md | f4d1c9159d33d61f0aa6ad1bb6eafa4a751d0654 | 1–48 | **COMPLETE**, prior report. Plausibility and no gap arithmetic in prose. |
| .claude/guardrails/quality/guardrail-situational-combat-selection.md | fda0d33563c293cf088cac7c3a0c49cf875b6d96 | 1–51 | **COMPLETE**, prior report. Situation, not a grade ladder. |
| .claude/skills/narration-novel-book-structure-law/SKILL.md (2) | fdc20da4cd300a5b2744becf55b845679a1dbd4a | 479–511, 1178–1331 | **COMPLETE**. No conflicts: authorized Yun-to-Varya break at 107–111; brackets advisory. |
| .claude/skills/cultivation-power-and-lifespan-law/SKILL.md (3) | 450f042fd47ad5b47e5ee593a04924c4cf533e88 | 1329–1496 | **COMPLETE**. No conflicts: equal pairings and priced hold, no burst, one-hour repair and bed rest. |
| .claude/skills/cultivation-move-taxonomy-law/SKILL.md (6) | 21159ee38118198f5bf1edad0dc3f2dd6163fc01 | 623–824, 1018–1328 | **COMPLETE**. See 219, 223; correct grade marks at 57, 61; lower-grade renderings may be compact. |
| .claude/skills/narration-novel-creative-flexibility-law/SKILL.md (28) | 5239d3b57055803b2fc31131ec3431e97d62a1b9 | 755–848, 1402–1669 | **COMPLETE**. First Grip lawful speech/narration at 95/119; consultation cannot be proved by prose; no reopening keeper ruling. |
| .claude/skills/narration-dialogue-and-social-interaction-law/SKILL.md (29) | fccf3ebc4673c7d9d5f36a37bc479cb2eb970ebc | 65–268, 315–442, 677–704, 822–1185 | **COMPLETE**. No new blocking conflict found: ward and floor forms, meaningful silences and Level-Once cues fit; full own-signature checks need the profile lanes. |
| .claude/skills/spec-story-specification-law/SKILL.md (38) | aad442f7e201a88f8c3171d32cb50c47bb54f2f5 | 127–151, 152–220, 221–240, 241–257, 258–284, 285–334, 335–353, 354–371, 372–391, 392–410, 411–420, 421–429, 430–440, 441–455, 456–474, 475–500, 501–526, 527–545, 546–550, 551–555, 556–586, 587–620, 621–649, 748–770, 771–782, 783–790, 791–810, 811–835, 836–853, 854–874, 875–895, 896–906, 907–908, 909–912, 913–932, 933–951, 952–967, 968–983, 984–998; 650–687 prior COMPLETE. | **COMPLETE** for requested ranges. Confirmed whole mode, POV, markers, and seams at 3, 67–69, 103–111, 303–311; fight records are present in Spec 351–366, 444–459, 539–555, and combat mentions fit 199–205, 311–321, 407–417. Scope brackets are advisory. Lifecycle, confirmation, amendment, and sync rules govern records, not prose; no Gate 2 sync is due on this read-only draft. Spec 971 records a draft-time naming instruction, not proof of handoff. No other new conflict found. |
| .claude/skills/character-behavioral-synthesis-law/SKILL.md (39) | 9b68a2c20a863d19185f9e8f1aa8546f1ebe5c7b | 256–351, 3199–3370, 5115–5379, 5803–6103, 6104–6241, 6297–6344 | **COMPLETE** for requested ranges. The ward and yard show group conduct in action (41–55, 107–127, 493–519); absence of a group pattern is informational, not proof of an individual rank/seam violation. Kerra and Bennet have Tier C behavioral rows; age-band cues include Kerra's hunger and cord (313, 467, 559) and Bennet's fatigue (371–381, 567). Visible cues do not substitute for matching every registered anchor in the excluded profiles. Spec 816 settles keeping the affected roles Tier D, but the exact Gate 1 handoff remains unverified. Registered baseline, planned drift, and actual change are distinct; no new crossing or departure requiring a new change finding was established in the scoped comparison. Check #21 rulings stand. |
| .claude/skills/manual-and-weapon-style-law/SKILL.md (42) | 8a2ea7b67a60d15cd05d3951a08e1e17f6031ffb | Area 6: 396–532; Areas 10–12: 762–1046, 1047–1179, 1180–1273. | **COMPLETE** for requested Areas. The Blood-stage bout spends stamina, not qi (199–205, 213–265); the Senior bouts use qi as their registered move rows allow (321, 327, 415–417). Admission is distinct from Usability and personal ownership. All 22 names use active move rows, not invented stock; marking follows move type, not parent grade (57, 61). The settled Area 05 links are training prerequisites, not an on-page sequence. Varya and Aegon handle practice equipment, not acquired manuals (117–127). Ledger structure, validation, stock/rename controls, and Gate 2 recording are process rules; no write or fresh ledger validation was performed here. |
| .claude/skills/cultivation-battle-plausibility-law/SKILL.md (44) | 8c59035b2280f7a441776dfe4309f775172177c2 | 28–102, 103–184, 185–268 (prior COMPLETE), 269–296, 297–348, 349–367 (worked example, not governing Ch004) | **COMPLETE** for triggered Areas 1–9. Area 4 screened, no gifted lift triggered; Area 11 records dependencies/amendments, not a separate Chapter 004 mechanic. Equal early pairings; the paid hold at 403–495 uses rotations and exhaustion, no fair win by a lower fighter. |
| .claude/skills/cultivation-situational-combat-law/SKILL.md (45) | 8876edb279e520a69adff92907f4b921df4facb8 | 1–57, 58–108, 109–170, 171–220, 221–270, 271–311, 312–351, 352–414 (prior COMPLETE, also checked) | **COMPLETE**. The three regulated bouts fit the packed-earth ring and stop conditions; valid weapon shapes, reachable targets, short counters, rotation, restraint and shown fatigue. See choreography candidates at 219/223; no fixed ladder or hidden lift. |

Part 38 manifest boundaries: Area 2 starts 127, Area 3 starts 501, Area 4 starts 587, Area 5 starts 621, Area 6 starts 650, Area 9 starts 748. Part 39: Areas 4, 23, 34–35, 41–44 and 46 route to the requested ranges; starts 256, 3199, 5115, 5238, 5803, 6035, 6104, 6160, 6297. Part 42: 396–532 and 762–1273 are Areas 6 and 10–12 (starts 396, 762, 1047, 1180). Part 44 Areas 1–9 start at 28, 65, 103, 167, 185, 243, 269, 297, 317. Part 45 Areas 1–12 start at 28, 58, 87, 109, 141, 171, 187, 203, 221, 237, 271, 352.

## Supporting evidence and lane boundaries

| Path | Pinned blob | Ranges and status |
|---|---|---|
| .claude/story-memory/phase-section-part-chapter-area-specs/phase-1/section-1/part-1/chapter-004-spec.md | 7095b6a71b25133b12b5ccf0105f8decc5445bd2 | **COMPLETE**, 1–977, carried forward from the full pinned read. Compare especially 48–75, 140–175, 351–366, 444–459, 539–555, 813–816, 964–977. |
| .claude/story-memory/phase-section-part-chapter-area-specs/phase-1/section-1/part-1/part-1-spec.md | 740e5d96635135b6a9f4fe3230f9d16e532bb2db | **COMPLETE** for prior targeted blocks 12–26, 246–251 only; not a whole-file certificate. |
| .claude/story-memory/phase-section-part-chapter-area-specs/_index.md | 694eb2948f15aa17c62e51845fca482ac2ea3cb0 | **COMPLETE** for scoped chain rows 94, 100, 110: Section, Novel-Part and Chapter all CONFIRMED. |
| projects/novel-starward-saga/phase-1/section-1/part-1/Chapter 003 - The Lone Banner.md | 3ef70ff9bef3b82625c6cb7acecbf3f5995261eb | **COMPLETE** for prior seam evidence 316–460 only. |
| .claude/story-memory/ledger-people-society-faction/aster-house.md | a0e0ce7fc072aed973c1eff759ec83d55eae54af | **COMPLETE**, prior 1–150. |
| .claude/story-memory/ledger-worlds-location/sapphire-ascent-foundation-yard.md | 930759bdbb0ce470bf8f84a6dd2ec678b3a035c1 | **COMPLETE**, prior 1–119. |
| .claude/story-memory/ledger-worlds-location/azorion.md | 975bc8a35851a871899b1eff713caf63f57a5404 | **COMPLETE**, prior 1–206. |
| .claude/story-memory/ledger-worlds-location/azure-sky-kingdom.md | b1764ce01ee13b401661c8145378665398723eb5 | **COMPLETE**, prior 1–239. |
| .claude/story-memory/ledger-worlds-location/sapphire-ascent-academy.md | 19e5867bc355aecb63586e70f7a91cbefe835415 | **COMPLETE**, prior 1–177. |
| .claude/story-memory/ledger-character-hero/varya.md | e775fcd6a3b01e9f954bab6ec1a276012be17ebf | **NOT COMPLETE in this lane**; other lane owns whole 1–1145. |
| .claude/story-memory/ledger-character-hero/aegon.md | 97fb25e6857d09802819957d9c4a177aa1bdabb1 | **NOT COMPLETE in this lane**; other lane owns whole 1–1204. |
| .claude/story-memory/ledger-character-hero/valia.md | 835381c7bcf113b74ee73ff8363bbd24d34d3f54 | **NOT COMPLETE in this lane**; other lane owns whole 1–1237. |
| .claude/story-memory/ledger-character-side/yun-ashvale.md | 4c19e5d412ceb048380d4a7a1ccd40e73ed6eac4 | **NOT COMPLETE in this lane**; other lane owns whole 1–1000. |
| .claude/story-memory/ledger-character-side/kellan-rothe.md | b3df4cc416f7ef3b38bdd7c2ebdad86a22a1c007 | **NOT COMPLETE in this lane**; other lane owns whole 1–1114. |
| .claude/story-memory/ledger-character-side/max-pryce.md | 3ebde7de87a0b7123b456cdd1e8a12b8d3e4c499 | **NOT COMPLETE in this lane**; other lane owns whole 1–494. |
| .claude/story-memory/ledger-people-society-faction/nine-halls.md | 0ecf4533e2c406508b4f68e61b2dccfaf9568adb | **NOT COMPLETE in this lane**; other lane owns whole 1–310. |

## Consolidated conflicts and findings

| Chapter lines | Evidence and disposition |
|---|---|
| 63–89 | **Stale registry staging, not a new prose defect.** Ida's Tier D row describes older doorway/cloth-folding and answer staging; Chapter Spec 188 plans windows and no answer. |
| 219 | **Rendering difference.** Foiblestay's CSV describes the beat and immediate return thrust; prose shows the beat. Chapter Spec 366 expressly offers it as a deflection. The missing thrust is not proof of illegal access or a wrong defensive function. |
| 223 | **Rendering difference.** Tanghusk's CSV describes blade angled down before the face against a head cut. Prose shows a hilt-across shield against an opening above the wrist. Blade geometry is unclear; the Spec expressly offers the shield. Do not treat this alone as a verified impossible move. |
| 379, 491 | **Informational directness candidates.** “That was the whole answer” and “That was the strange part” explain beats already shown. They are in separate Area blocks, not a three-instance Area pattern. |
| 403, 505, 539, 543, 547, 551 | **Evidence gap, not an automatic pre-Gate-2 ledger defect.** Hedran Wrenstave, Almet Drayfen, Ostrel Ternlow, Jorven Bramfold, Audren Fenbuck, Isbet Holtwick, Noll Tallowby, Lisset Wainsedge, and Brina Cobblett have no exact-name rows in either pinned side registry. Spec 816 settles keeping the roles Tier D; 971 directs fresh screened names be brought to the author. The present record does not prove the exact named handoff or its Gate 1 codes; the registry rows would be written at Gate 2. Do not reopen the tier ruling or presume approval was denied. |
| 403–495 | **Lawful paid hold; report-only strain route, not a failure.** The lower side rotates across a two-person front (403–405, 439, 457–469), pays in breathing and bruising (471–487), and holds until the stronger fighter asks the judge to end it (493–495). No lower side wins a fair pairing, no limit break and no on-page gap arithmetic. Spec 548–555 and 903 preserve the planned result. |
| 193–303, 307–389, 391–495 | **Situational comparison.** Packed earth, marked edge and audience constraints are visible; Kerra changes range and touches the forearm (265), Bennet's defense/replies play through guard and range (313–355), Max pivots from the bind (417), and disarms without striking the unarmed hand (479–483). Named moves do not displace the action. No weather, concealed rank, monster, tech weapon or protectee geometry requires a different move. |
| 55–91 | **No new move-cost conflict.** Failed quick healing supplies cause for channeled Advanced mending (55–61); hands stay in place, the repair takes an hour, and Valia rises slowly and steadies herself on the rail (61–69, 91). |
| 67–69, 103–111, 303–311 | **No new spec/structure conflict.** Planned ward skip, scene/date change and authorized Dual-POV opening; corrected Area 03/04 join carries the exact moment without a fresh scene break. |
| 199–201, 173, 493, 513–575 | **Closed findings stay closed.** Keeper attribution and “my father” are not re-audited as defects. The recorded behavioral rulings, including Valia's historical act only, Aegon's explanation, Yun’s candor/questions, and Varya’s concealment, are not reopened. |

### Check output

```
Area markers: 1, 101, 191, 305, 391, 499
Date lines: [3, 105]
Em-dash lines: []
Listed modern slang lines: []
Narration contraction candidates: []
```

The targeted rerun measured 10,198 words against 9,900–12,960 and found all six Area blocks within the approved stretch; that result is carried forward for the identical attachment, not remeasured here.

# Gate 1 targeted rerun — Chapter 1.1.1.004, *The Measure of a Gift*

**Overall: HOLD.** Check #18's outstanding seam discrepancy is fixed. Checks #1 and #2 do **not** pass: the required evidence reads were not all completed or certified. These are audit-coverage blockers, not new prose defects. The other 21 checks stand as PASS from the prior re-audit, as instructed; 16-J remains excluded. Do not proceed to Gate 2 on this report.

| Check | Verdict | Finding |
|---|---|---|
| #1 — Parts checked | **FAIL — evidence** | The Chapter Spec ending and the directly governing whole-mode rule were read. I could not certify the required complete Spec read or every required governing skill section and guardrail. See exact known coverage and outstanding sources below. |
| #2 — Ledgers checked | **FAIL — evidence** | Fresh whole reads of Aster House and the Academy foundation yard are complete. The whole flagged profiles and remaining whole owner reads were not certified. Matching registry/CSV rows are not whole-ledger reads. |
| #18 — Spec conformance | **PASS — targeted rerun** | Lines 303–307 close the only outstanding finding. Unchanged Area, Scene Map and settled-item comparisons are carried forward from the prior re-audit, not claimed as freshly re-audited. |

## Attachment and repository identity

- Audited `/home/ubuntu/attachments/93f4475d-8cf5-4913-bd86-736c0552a6d6/chapter-004-gate1-fix.md` — Git blob `fe17228ac7f597b0dfb61c95c3c9070eb4406bb4`, **575 lines, 10,198 words**.
- Comparator `/home/ubuntu/attachments/ff53ad5b-b738-4997-a23b-b96e679034f5/chapter-004-gate1-fix.md` — blob `009b619b5a6be12073cba9ff11cdec0b0b883170`. The only diff hunks are `@@ -303 +303 @@` and `@@ -307 +307 @@`. Keeper attribution at 199 and the heavier pupil's reply at 201 are unchanged.
- The repository whole-mode counting functions returned `Area words: 1,766 / 1,652 / 1,656 / 1,657 / 1,738 / 1,729` and `Chapter: 10,198 words of T = 18,000 (56.7%); allowed 9,900 to 12,960 words: PASS`. Each Area is within 1,650–2,160 words; the Spec permits the stretch for each. The counting functions were extracted from `.claude/tools/chapter_builder.py` to avoid the unavailable DOCX import; this was not a DOCX build.
- `HEAD` and `origin/main`: `cc9164a250e2aaf9429ff30899a15d8d5a953964`. `git status --porcelain` returned no entries. No repository writes, commits, PRs or Gate 2 actions.

## Check #18 — seam comparison

Part 38 Rules 6.1.1–6.1.5, particularly the whole-Chapter Scene Map and join comparison in Rule 6.1.5, govern. Section 1.1 (v1.10), Novel-Part 1.1.1 (v1.11), and Chapter 1.1.1.004 (v1.1) are CONFIRMED.

| Plan | Final attachment | Disposition |
|---|---|---|
| Spec 145: Kerra is on the bench; heavier pupil beside her rubbing his wrist; Yun's hand has fallen; next pair in motion. | 303: “The Grandmaster's hand had fallen.” The heavier pupil steps over the white, then “sat beside Kerra and rubbed his wrist.” The girl approaches along the benches. | The seating/wrist discrepancy is fixed. The clearing of the ring is still shown. |
| Spec 145, 440–442, 465–467: continue the same scene immediately; Bennet waits until the ring is clear and the pair proceeds to the salute. | 305 is a hidden Area marker, not a scene break. At 307 Bennet is poised at the post, “stepped out to meet the girl,” and waits at the white until she reaches it. The two raise their swords in turn; 309–311 continue the terms and level cue. | No new opening, skip or POV change. The ring has already been vacated on the preceding line of prose. The wait survives without restating what 303 shows. |

| Area | Disposition |
|---|---|
| 01, 1–100 | Carried forward: Day 2, Varya, Aster House, failed quick repair then sustained mending, unanswered road fragment, quiet landing. |
| 02, 101–190 | Carried forward: Day 8 and visible scene break, Yun at 107, break at 109, then Varya; bench/rack and first unanswered “not yet.” “My father” at 173 is an author-approved variant, not a finding. |
| 03, 191–304 | Carried forward: keeper attribution 199, reply 201, plain explanation 205, first bout ends with yield and a wrist check. Fresh: corrected bench placement at 303. |
| 04, 305–390 | Fresh: 307 continues from 303 at the same moment. Later bout, answer and turn to Max unchanged. |
| 05, 391–498 | Carried forward: rotation, no hidden reach, no clear touch, judge calls the draw. Situation menu is not a sequence. |
| 06, 499–575 | Carried forward: practice/control address, unanswered questions and Varya's first concealment cost. No author ruling reopened. |

## Source map — read evidence, not just file identity

**Graph lookups:** `Part 2`, `Part 3`, `Part 6`, `Part 28`, `Part 29`, `Part 38`, `Part 39`, `Part 42`, `Part 44`, `Part 45` in `canon-graph/lookup/parts.tsv`, using defining rows to locate the tracked skills. Graph results route evidence; they do not establish canon. Blob IDs below are the pinned HEAD identities. All stated ranges are inclusive. An accessible source with unfinished reading is **not** an unreachable source.

### Spec, process and manifest evidence

| Exact path | HEAD blob | Range and status | Finding / disposition |
|---|---|---|---|
| `.claude/story-memory/phase-section-part-chapter-area-specs/phase-1/section-1/part-1/chapter-004-spec.md` | `7095b6a71b25133b12b5ccf0105f8decc5445bd2` | **1–977 COMPLETE** (unclipped chunked reads across 1–100, 101–148, 149–221, 222–251, 251–337, 338–352, 351–454, 455–550, 551–602, 601–697, 698–771, 772–819, 820–858, 853–977). | Full Chapter Spec certified unclipped. Header, Scene Map, Level Table, Areas 01–06, Engagement Ledgers, Situation menus, Behavioral Plans, and Section 7 Audit/Settlement Notes verified; no new prose defect found. |
| `.claude/story-memory/phase-section-part-chapter-area-specs/phase-1/section-1/part-1/part-1-spec.md` | `740e5d96635135b6a9f4fe3230f9d16e532bb2db` | 12–26, 246–251; selected parent blocks (prior direct evidence). | Parent in force; not a substitute for the active Chapter Spec. |
| `.claude/story-memory/phase-section-part-chapter-area-specs/_index.md` | `694eb2948f15aa17c62e51845fca482ac2ea3cb0` | 1–116 file extent; status entries inspected, not whole-certified here. | All three links confirmed. |
| `projects/novel-starward-saga/phase-1/section-1/part-1/Chapter 003 - The Lone Banner.md` | `3ef70ff9bef3b82625c6cb7acecbf3f5995261eb` | 316–460 (prior direct seam read). | Carries in Roke's injury, death report and Valia's departure, unchanged by the seam revision. |
| `.claude/guardrails/audit/guardrail-forced-read-discipline.md` | `fe0d6b1efb6bab0a7698729110a15d5de11aaa38` | 1–217 COMPLETE (1–104, 105–171, 172–217). | Exact routes, whole reads for possible failures/flagged profiles, and distinct shared-registry row reads. |
| `.claude/guardrails/audit/guardrail-audit-gate-law.md` | `4ca81a6fb1cf37572797e6ad12b1b8dbde66419e` | Required whole 1–415 not certified; 1–28 and selected whole-Chapter law directly examined. | Defines #1/#2 as checks of canon/ledger coverage. |
| `.claude/agents/continuity-checker.md` | `8ee50c0ba9fa043449b3d17605634800626df4c1` | 68–119 targeted; whole 1–815 not certified. | Check sequence and evidence checkpoints. |
| `.claude/commands/create-chapter.md` | `e18676c3246097e168aad8c2f663072746988562` | 1–464 file extent; selected Step 5 material previously inspected; not a certified whole read. | Whole-mode gate route. |
| `.claude/guardrails/ledger/guardrail-story-spec-law.md` | `155fafec287f08dcbc1336675ca3894f26d60c09` | **1–70 COMPLETE** (1–45, 41–70). | Chapter Spec full read, in-force chain and exact continuation; ledger still owns established facts. |
| `.claude/guardrails/quality/guardrail-level-once.md` | `93ee92e2e64e32e60064e6a7f9534284ec684205` | 1–29 COMPLETE. | A level is shown once or as the Mention table directs; combatants' levels must still be known. |
| `.claude/guardrails/authority/guardrail-consolidated-skill-reading.md` | `6238f20557b5491c2763729b1654e61e094bd20a` | **1–86 COMPLETE**. | One tracked skill per Part; 43 Part skills + 1 reference skill. |
| `.claude/guardrails/quality/guardrail-plain-language.md` | `b44d9e98780dc7e22b0dbb74f43410acc2fe94ec` | 1–407 whole read not certified. | Plain-language route; no complete-read credit. |
| `.claude/guardrails/quality/guardrail-battle-plausibility.md` | `f4d1c9159d33d61f0aa6ad1bb6eafa4a751d0654` | **1–48 COMPLETE**. | Engagement plausibility, no arithmetic in prose. |
| `.claude/guardrails/quality/guardrail-situational-combat-selection.md` | `fda0d33563c293cf088cac7c3a0c49cf875b6d96` | **1–51 COMPLETE**. | Situation and legal moves; no order ladder. |
| `.claude/canon-manifest/domain-map.json` | `036233a8f39c684e6f8b190839f171135ec563a8` | 1–272; live parse at routing and pre-comparison checkpoints. | Domain routing only. |
| `.claude/canon-manifest/dependency-graph.json` | `43dff182cf5c71c364464d8a4b1175417f036c8d` | 1–3837; live parse at routing and pre-comparison checkpoints. | Dependency routing only. |
| `.claude/canon-manifest/skill-index.json` | `077a29c05f63cfd135ee057038e1b5fdc97bc2b6` | 1–117353 file extent; matching records for the ten Parts, live parsed at both checkpoints. | Exact skill routing; not a substitute for rule text. |
| `.claude/canon-manifest/ledger-architecture-map.json` | `ab07f4c179e75e50cec60d9cb6ae6f2f8a86f94b` | 1–163; live parse at both checkpoints. | Routes to entity or registry owner. |

Manifest checkpoint identity matched HEAD, index and unfiltered worktree. That does not make the second checkpoint's required semantic read set complete. No verified-read cache hit is claimed for the outstanding reads.

### Skill routes

The ranges below identify routed read targets and their disposition; except where a range is expressly marked read, identity and routing do not certify a semantic read. Further expansion may be required under the forced-read law.

| Part / exact path | HEAD blob | Coverage / open read target | Finding / disposition |
|---|---|---|---|
| 2 `.claude/skills/narration-novel-book-structure-law/SKILL.md` | `fdc20da4cd300a5b2744becf55b845679a1dbd4a` | Area 4 (479–511) and Area 9 (1178–1331), not certified. | POV and Chapter/Area scope. |
| 3 `.claude/skills/cultivation-power-and-lifespan-law/SKILL.md` | `450f042fd47ad5b47e5ee593a04924c4cf533e88` | Areas 7–8 (1329–1496), including Rule 7.5 at 1386 onward, not certified. | Power comparison, reserves and recovery. |
| 6 `.claude/skills/cultivation-move-taxonomy-law/SKILL.md` | `21159ee38118198f5bf1edad0dc3f2dd6163fc01` | Areas 4–6 (623–824), 11–12 (1018–1328), not certified. | Move/realm requirements, costs, registration and marking. |
| 28 `.claude/skills/narration-novel-creative-flexibility-law/SKILL.md` | `5239d3b57055803b2fc31131ec3431e97d62a1b9` | Areas 13 (755–848), 19–20 (1402–1669), not certified. | Narration, author decisions and naming. |
| 29 `.claude/skills/narration-dialogue-and-social-interaction-law/SKILL.md` | `fccf3ebc4673c7d9d5f36a37bc479cb2eb970ebc` | Areas 2 (65–268), 4 (315–442), 12 (677–704), 16 (822–1185), not certified. | Format, voice, cultivation visibility and address. |
| 38 `.claude/skills/spec-story-specification-law/SKILL.md` | `aad442f7e201a88f8c3171d32cb50c47bb54f2f5` | Area 6, 650–687 COMPLETE; implicated schema, authority and chain sections in 127–586, 587–649 and 748–998 not fully certified. | Rule 6.1.5 closes the targeted #18 comparison, not Part 38's entire read set. |
| 39 `.claude/skills/character-behavioral-synthesis-law/SKILL.md` | `9b68a2c20a863d19185f9e8f1aa8546f1ebe5c7b` | Candidate ranges 256–351, 3199–3370, 5115–5379, 5803–6103, 6104–6241, 6297–6344; further routed Layers within 1–7152 not certified. | Tier registration, collective codes, child anchors, evolution and Checks #20/#21; no settled author ruling reopened. |
| 42 `.claude/skills/manual-and-weapon-style-law/SKILL.md` | `8a2ea7b67a60d15cd05d3951a08e1e17f6031ffb` | Areas 6 (396–532), 10–12 (762–1273), not certified. | Manuals, eligibility and registration; eligibility is not scene ordering. |
| 44 `.claude/skills/cultivation-battle-plausibility-law/SKILL.md` | `8c59035b2280f7a441776dfe4309f775172177c2` | Areas 5–6, 185–268 COMPLETE (185–212, 213–242, 243–268); no claim for other ranges. | Engagement Ledger structure, offsets and no gap math in prose. |
| 45 `.claude/skills/cultivation-situational-combat-law/SKILL.md` | `8876edb279e520a69adff92907f4b921df4facb8` | Area 12, 352–414 COMPLETE (352–370, 371–389, 390–414); earlier triggered mechanics not fully certified. | Situation line is a menu; old on-page move order was repealed. |

### Whole ledger owners and flagged profiles

| Exact path | HEAD blob | Coverage / required range | Finding / disposition |
|---|---|---|---|
| `.claude/story-memory/ledger-people-society-faction/aster-house.md` | `a0e0ce7fc072aed973c1eff759ec83d55eae54af` | 1–150 COMPLETE (1–48, 49–95, 96–150). | Valia heads the house; technology and cultivation used together; healers withhold verdict until they hold one. Wound cause stays held. |
| `.claude/story-memory/ledger-worlds-location/sapphire-ascent-foundation-yard.md` | `930759bdbb0ce470bf8f84a6dd2ec678b3a035c1` | 1–119 COMPLETE (1–45, 46–75, 76–100, 101–119). | White sand groove, benches, loud floor, plain “not yet,” correction beside the learner; no royal vocatives. |
| `.claude/story-memory/ledger-character-hero/varya.md` | `e775fcd6a3b01e9f954bab6ec1a276012be17ebf` | Whole 1–1145 not certified. | §7 address and concealment cost routed; approved variant and CAT-5 stay closed. |
| `.claude/story-memory/ledger-character-hero/aegon.md` | `97fb25e6857d09802819957d9c4a177aa1bdabb1` | Whole 1–1204 not certified. | §1 voice and behavior/evolution routed; plain explanation approved. |
| `.claude/story-memory/ledger-character-hero/valia.md` | `835381c7bcf113b74ee73ff8363bbd24d34d3f54` | Whole 1–1237 not certified. | §3 and Evolution Entry 9 distinguish training from first on-page use; earlier author decision stays closed. |
| `.claude/story-memory/ledger-character-side/yun-ashvale.md` | `4c19e5d412ceb048380d4a7a1ccd40e73ed6eac4` | Whole 1–1000 not certified. | Voice and collective code routed; friendly hall delivery and earlier question habit stay closed. |
| `.claude/story-memory/ledger-character-side/kellan-rothe.md` | `b3df4cc416f7ef3b38bdd7c2ebdad86a22a1c007` | Whole 1–1114 not certified. | Head Elder, round and held items routed. |
| `.claude/story-memory/ledger-character-side/max-pryce.md` | `3ebde7de87a0b7123b456cdd1e8a12b8d3e4c499` | Whole 1–494 not certified. | Affinity, kit, rail conduct and judge's call routed. |
| `.claude/story-memory/ledger-people-society-faction/nine-halls.md` | `0ecf4533e2c406508b4f68e61b2dccfaf9568adb` | Whole 1–310 not certified. | Headmaster/Head Elder, academy addresses and collective code routed. |
| `.claude/story-memory/ledger-people-society-faction/azure-sky-kingdom-state.md` | `470cf26be6017da13bddad46848c021cb2ddc575` | Whole 1–739 not certified. | Ward address/office ownership and governance routed. |
| `.claude/story-memory/ledger-worlds-location/azorion.md` | `975bc8a35851a871899b1eff713caf63f57a5404` | **1–206 COMPLETE** (1–125, 126–206). | Capital and Academy owner route verified; Aster House siting OPEN-AUTHOR. |
| `.claude/story-memory/ledger-worlds-location/azure-sky-kingdom.md` | `b1764ce01ee13b401661c8145378665398723eb5` | **1–239 COMPLETE** (1–135, 136–239). | §5.5 school and §5.16 hospital/Aster House pointer verified. |
| `.claude/story-memory/ledger-worlds-location/sapphire-ascent-academy.md` | `19e5867bc355aecb63586e70f7a91cbefe835415` | **1–177 COMPLETE** (1–134, 135–177). | Academy relationship, nine halls, address, and location code verified. |
| `.claude/story-memory/ledger-manuals/eligibility-rules.md` | `c416bc5be06ac61a713f860b86b264be203ce55b` | **1–60 COMPLETE**. | E3 link prerequisites are not a scene-order rule; verified. |

### Shared registries and Manual Ledger matches

| Exact path | HEAD blob | Read evidence / disposition |
|---|---|---|
| `.claude/story-memory/ledger-character-side/_index.md` | `aa8b046d481a3b675031931be1ef915fd16f934d` | 185–189 directly visible: Tier C registration context and Kerra's behavior row. Ansel Roke and Bennet matching records routed; not certified complete for all implicated lines. The profile records here are matching blocks, not separate whole files. |
| `.claude/story-memory/ledger-character-side/_tier-d.md` | `c3fc64dc60045ada2827c3e8e0060e8fab795737` | 1–245 file extent; Thaxter, Norcott, Ingram and ward carry-ins had selected matching rows inspected; exact set not certified. Tier C profiles belong to the side-character index, not this registry. |
| `.claude/story-memory/ledger-worlds-location/_index.md` | `7957ff64adab051ff0b672191ceb61388ed42a0e` | 1–263 file extent; location pointer rows routed, exact matching coverage not certified. |
| `.claude/story-memory/ledger-worlds-calendar/_index.md` | `df0767c127dd2067695410b44e6469706a063566` | 60–68 directly read; 226 and 240–241 located. Current clock Day 3; last written Chapter 003 present date Day 2. Chapter 004 planned step back is not a clock rollback. |
| `.claude/story-memory/ledger-named-items/_index.md` | `df761ad53274c87e9b0804ec2fdfbd126edaa8ca` | 1–143 file extent; First Grip/Brightwater Wash routed, exact matching coverage not certified. |
| `.claude/story-memory/ledger-named-moves/_index.md` | `7a785cf168a78d9c1368783c06b6c56af6e4265b` | 1–177 file extent; healing and sword move rows routed, exact whole matching set not certified. |
| `.claude/story-memory/ledger-manuals/moves/intermediate/STS.csv` | `9da0fd49093a8296e70e17b1f8478c18803d3f21` | 2 and 18, prior direct matching reads: Fuller Scorer draw/cut and Coasting Feint bound-blade turn. |
| `.claude/story-memory/ledger-manuals/manuals/intermediate/STS.csv` | `5499af9b9596590ed985cd23a9fb60b22aef2cc7` | 2 and 4, prior direct matching reads; manual IDs support the two move routes. Other triggered manual/kit/move rows not certified as a complete set. |

## Remaining work

No mapped required file is known to be inaccessible. The remaining problem is unfinished direct reading, including accessible ranges where tool output clipped, not a missing source or a text change to request from the author. Finish and ledger the outstanding exact sections, whole owner/profile reads and matching registry rows before converting #1 or #2 to PASS. The keeper attribution and the closed #21 rulings are not blockers and should not be reopened.

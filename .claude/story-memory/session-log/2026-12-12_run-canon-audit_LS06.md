# /run-canon-audit 2026-12-12 — instance LS06 log

- INSTANCE: LS06
- LANE: ALCA Mode B, ledger-facing (protocol section D)
- CATEGORY: 7 (Ledgers and specs)
- DATE: 2026-12-12
- TEMPLATE: ledger-schema-law 2.1 Side Character (skills/ledger-schema-law/SKILL.md lines 114-383); Part 39 Area 41 (character-behavioral-synthesis-law lines 5801-6028)
- FILE GROUP (each read in full), under `.claude/story-memory/ledger-character-side/`:
  1. maren-cole.md
  2. ossian-kade.md
- Index: `_index.md` of the folder is owned by LS01; this instance Grepped it for its two rows (lines 41-42, 112-113, 344, 346, 382-383, 457-458) and compared.
- Mode: read-only; this log is the only file written.
- Guardrails read: guardrails/_index.md, guardrail-canon-scorecard.md, guardrail-alca.md, guardrail-ledger-schema-law.md, guardrail-ledger-update-law.md, guardrail-prohibited-creative-acts.md; commands/clean-slate.md (Scrub rules, Verify list).

## Status

- maren-cole.md: DONE, read in full (975 lines).
- ossian-kade.md: DONE, read in full (946 lines).
- NOT READ: none.

## Sweeps run over both files (Grep)

- Forbidden realm vocabulary (all ten terms, case-insensitive): 0 hits in either file (AL-6 clean).
- Clean-slate residue tokens (Gate 2, Gate 1, as-built, rollback, (Ref: 1., WRITTEN, DRAFTED, COMPLETED, Last Sync, on page, the page, established in, Area block): Maren 15 hits and Ossian 10 hits, all judged lawful (rule text such as "Gate 1 Check #21", schema labels such as "Paid on the page at" and the "written at Gate 2 by the Post-Write Ledger Update" footer, craft statements such as "legible on the page", and the substring "unestablished in"). No Chapter number, `(Ref: 1.`, as-built, rollback or Last Sync citation in either file.
- Dates: Maren 2026-12-11 (header), 2026-10-08 (F01), 2026-08-23 (registration). Ossian 2026-12-11, 2026-10-08 (F01), 2026-10-17 (author [KEEP PROFILE] rulings on items 1, 5 and the 2026-10-17 address ruling), 2026-08-23, 2026-08-24 (correction entry C1), 2026-10-23 (ruling, see F16).
- `## Section 14`: absent in both files (F05).

## Findings

### LS06-F01 | MAJOR | cat 7 | maren-cole.md:213 | STRUCTURAL: no
- Quote: "contractions are now lawful in this character's dialogue (Part 29 Rule 29.2.1.1c as amended) and stay barred in narration"
- What is wrong: a stale amendment note inside the "Rules 29.2.1.1b and 29.2.1.1c" registration bullet. Part 29 Rule 29.2.1.1c now reads "Contractions: Barred in Narration AND in Dialogue, Mandatory (Canon Amendment 2026-10-16, reversing the Canon Amendment of 2026-10-08)" (skills/narration-dialogue-and-social-interaction-law/SKILL.md:75; Rules 29.2.1.7a(6) at :103 and 29.2.1.7b(6) at :106 repeat "Contractions stay barred"). The same bullet opens "contractions are categorically prohibited", so it contradicts itself, and the bracket tells a later agent a drafted line "may use contractions", which Gate 1 Check #4 FAILs. Major (stale rule statement that steers drafting), not Critical: the skill is unambiguous and the bullet's own first sentence is right.
- Also at: ossian-kade.md:151 (identical bracket, same sentence).

### LS06-F02 | MINOR | cat 7 | maren-cole.md:891 | STRUCTURAL: no
- Quote: "Collective Behavior Code blocks are pending on the faction ledger (Part 37 Area 2.4)"
- What is wrong: stale status plus a wrong template cite. The ruling state's code is on disk and registered: azure-sky-kingdom-state.md:238 `## Collective Behavior Code (Part 39 Layer L19) (B/L)`, :242 "Code Status: Registered", :244 "Members currently bound" names Maren Cole (`maren-cole.md` §11.5) and Ossian Kade (`ossian-kade.md` §11.5), :292 records Maren's `L19-CONFORM-99` / `L19-SEAM-99`. The faction template is Part 37 Area 2.6 (Area 2.4 is the Location template). For Ossian the 11.5 line also lists "the Skysworn code; the Azure Guard code" as active codes, but azure-sky-military.md:789-790 says the parent state's code is registered and "Grand Marshal Kade ... [is] bound there" and that "Whether the Skysworn or the Azure Guard carries a distinct code of its own is NOT ESTABLISHED". Minor not Major: a Pre-Write check re-reads the faction block itself, so the stale pointer is corrected on contact.
- Also at: maren-cole.md:632 (`B39-L19-CONFORM-99` "collective code blocks pending on the faction ledger — see 11.5"); ossian-kade.md:855 (11.5, same sentence) and :575 (`B39-L19-CONFORM-99`, same clause).

### LS06-F03 | MINOR | cat 7 | maren-cole.md:369 | STRUCTURAL: no
- Quote: "THE THREE ERRORS MOST LIKELY WHEN DRAFTING HER."
- What is wrong: stale count in a heading; four numbered errors follow (lines 370-373; the fourth, "COINING A FORM FOR A RUNG BENEATH THE CLERK OF RECORD", was added later). Harmless to output.
- Also at: ossian-kade.md:308 ("THE THREE ERRORS MOST LIKELY WHEN DRAFTING HIM." with four items at 309-312).

### LS06-F04 | MINOR | cat 7 | maren-cole.md:939-948 (Section 12) | STRUCTURAL: yes
- Quote: "| P1 | — (PLANNED) | First kill — no kill history exists in canon and none is invented"
- What is wrong: Section 12 holds a baseline row `0` and seven PLANNED rows P1-P7 that restate Conditional Drift Map rows 1-7 (11.6, lines 904-910); none is an executed drift. The superseded-behaviors block (948) is a prose line ("none — no drift has executed ...") and not the template table `| Code | Superseded value | Reverts under | Last seen |`, so it is not "empty to its header". Part 39 Rule 39.41.5.1 says Section 12 "is created empty at registration"; Part 39 Area 41.2 and the template footer say it logs executed drifts; clean-slate Verify wants the log, Deferred and superseded tables empty to their headers or holding only lawful baseline. Drift Count reads 0 and every row is marked PLANNED, so nothing steers wrongly today: Minor. STRUCTURAL yes because the rule text and a folder-wide practice disagree (corin-vale.md:945 has the same "PLANNED rows P1-P6" footer) and the author must choose which governs (amend Part 39 Area 41.2 to allow baseline PLANNED rows, or empty the logs; Section 12 is append-only so the author must authorise the removal).
- Also at: ossian-kade.md:902-909 (rows 0, P1-P6 and a CORRECTION row C1 dated 2026-08-24), :913 (italic ruling note, F16) and :915 (superseded block again prose, no table header). Row C1 is a registration-time author ruling and is lawful baseline; it is listed only because it adds to the non-empty log.

### LS06-F05 | MINOR | cat 7 | maren-cole.md (end of file; Section 13 ends at line 972) | STRUCTURAL: no
- Quote: (absence) the last section is "## Section 13 — Current Condition (L)"; there is no `## Section 14`
- What is wrong: template 2.1 (ledger-schema-law SKILL.md:370-379) puts Section 14 "Evolution Entries" in "every hero, villain, side-character and monster ledger" (Part 43 Rule 43.4.1.1). Grep `^## Section 14` over story-memory finds 23 files (8 hero, 6 monster Kind, 4 villain, 5 side: corin-vale, gunnar-stavik, kellan-rothe, magnus-dalsen, max-pryce). The other 12 full side files lack it: bastion-crowe, bramwell-cog, brannic-ost, doran-fell, edran-voss, isolde-farrow, maren-cole, ossian-kade, selene-marrow, tamsin-holt, vaneth, yun-ashvale. guardrail-ledger-schema-law.md ("A field the template gains") says it is added when the entity is next touched at Gate 2, so this is a lawful pending item that ALCA must flag and not normalise: Minor.
- Also at: ossian-kade.md (same absence; last section 13 at 925-943).

### LS06-F06 | MINOR | cat 7 | maren-cole.md:854 | STRUCTURAL: no
- Quote: "none recorded"
- What is wrong: 11.3a Owed Beats holds no lines. Part 39 Rule 39.41.5.2 opens the block with one `OPEN` line per beat the character's codes owe, and 11 sibling full files carry the `| Rule | Code | Shown in Area |` table (ossian-kade.md:812-816, bastion-crowe, bramwell-cog, corin-vale, isolde-farrow, kellan-rothe, tamsin-holt, yun-ashvale, gunnar-stavik, magnus-dalsen, max-pryce). Maren's registered codes owe at least: `B39-L08-UNSEEN-99` (line 525, Rule 39.12.1.2, any character above Tier C), `B39-L13-MASK-99` (583, Rule 39.17.1.1, its own note says it "registers the public-private divergence"), `B39-L18-WEIGHT-99` (622, Rule 39.22.1.1, the same code Ossian's table lists) and `B39-L36-COST-99` (794, Rule 39.40.2.2). Her `L19-SEAM-99` is not `-01`, so Rule 39.23.1.2 owes her nothing (Ossian's note at :818 reads it the same way). With no lines the report-only Section-close Owed Beats line cannot list them. Minor: the line is information only and the rule lets an earlier-registered character get the block at its first Post-Write Ledger Update.
- Also at: selene-marrow.md:816 reads "none recorded" too (another instance's file).

### LS06-F07 | MINOR | cat 7 | maren-cole.md:20, 244, 387 | STRUCTURAL: no
- Quote: "*[L — Updated at every breakthrough, classification change, or CS%/TS%-triggering event]*" (244)
- What is wrong: template-label drift. Template 2.1 has `**Voice Register (per Part 29) (B/L):**` (file :20 has no "(B/L)"); a Section 1 footer "*[B — except the Voice Register and its Prosodic Signatures, which are B/L ...]*" (absent); a Section 2 footer naming "change of affinity or sovereignty (for the Relative Power line)" (absent at :244); and a Section 7 footer ending "Each relationship line carries a Trust Capital word (Part 27 Area 4.1)" (absent at :387; the Allies line at :310 also carries no Trust Capital word). corin-vale.md:225 and :377 show the same shorter footers, so this is folder-wide template-version drift that the "A field the template gains" rule covers, not a Maren-only defect.
- Also at: ossian-kade.md:20, 180, 329.

### LS06-F08 | MINOR | cat 7 | maren-cole.md:594 | STRUCTURAL: no
- Quote: "the state's condition-not-instruction institutional idiom, AZS §7.11, is her native form"
- What is wrong: the cited text is not where it is cited. Grep over story-memory (session-log excluded) finds "condition-not-instruction" only in maren-cole.md (26, 46, 594) and selene-marrow.md:578, never in azure-sky-kingdom-state.md. AZS §7.11 (lines 212-225) is "Weights, Measures, and the Levy Weighing" and reads "Plan baseline; no Area has yet shown any of it". The matching boundary line "azure-sky-kingdom-state.md §7.9–§7.11 scene material is excluded in full" (maren-cole.md:431, quoted at :43) names scene material that §7.9-§7.11 no longer hold (each now reads "Plan baseline"). A pointer to a note that no longer exists; the file fences it ("This field takes nothing from §7.9–§7.11 either way", :46), so it steers nothing: Minor.
- Also at: maren-cole.md:26, 46, 43, 431; ossian-kade.md:376 (same boundary line).

### LS06-F09 | MINOR | cat 7 | ledger-character-side/_index.md:344 vs maren-cole.md:208 | STRUCTURAL: no
- Quote (index): "Derived determinants (items 1, 5, 7, 9 as registered)"
- Quote (file): "Item 9, figures-first versus conclusion-first ordering — NOT REGISTERED"
- What is wrong: the index flagged-items row lists menu item 9 among Maren's derived determinants "as registered". Her §1 registers items 1, 5, 6 and 7 and records items 2, 3, 4, 8 and 9 as "DELIBERATELY LEFT UNREGISTERED" (:201), and the index itself says per-character status "is authoritative in that character's §1" (_index.md:408). So the index cell is wrong; the file is right. The index side belongs to LS01.

### LS06-F10 | MINOR | cat 7 | maren-cole.md:688 | STRUCTURAL: no
- Quote: "not applicable; no affinity of any kind is assigned or may be implied (§2; SM §2)"
- What is wrong: §2 now supplies Cultivation Affinity 65% and Technology Affinity 75% (maren-cole.md:237-238; ossian-kade.md:173-174 supply 70% and 75%), so "no affinity of any kind is assigned" is stale pre-supply wording that cites §2 for a claim §2 no longer makes. Affinity TYPE is still open, so the line is not wholly false, and a zone note directly above each Group VI fences the layer as conduct-only. Maren's file flags the same lines itself (:217-218, "STALE REALM-UNCLASSIFIED LANGUAGE IN SECTION 11 — FLAGGED, AND NOT CORRECTED") and leaves them to a Part 39 judgement; Ossian's file does not flag them. Minor: fenced, steers nothing today.
- Also at: maren-cole.md:471 (`B39-L02-THREAT-99` "registered realm-neutral (SM §2)"); ossian-kade.md:639 and :414 (same two lines).

### LS06-F11 | MINOR | cat 7 | ossian-kade.md:915 | STRUCTURAL: no
- Quote: "he has never appeared in surviving prose; the withdrawn material has no ghost and supplies nothing"
- What is wrong: leftover provenance wording about prose that was written and withdrawn; the story is unwritten, so "surviving prose" and "withdrawn material" refer to nothing on disk. Steers nothing (it says the material supplies nothing). Maren's equivalent (maren-cole.md:948, "she has not yet appeared in the written novel") is plain and true.
- Also at: ossian-kade.md:376 ("he has never appeared in surviving prose").

### LS06-F12 | INFO | cat 7 | maren-cole.md:233 | STRUCTURAL: no
- Quote: "Tier 3 active (any Tier 4 peak domains are named in the Phase 1 technology profile)"
- Observation: attributed to "azure-sky-kingdom-state.md §2, 'Technology Level (Part 8)'", but AZS:43 only says "As recorded in `ledger-worlds-kingdom-state/azure-sky-kingdom.md` Section 2 ... Firmament Lock (max Tier 6)". The Tier 3 figure sits at ledger-worlds-kingdom-state/azure-sky-kingdom.md:35 ("Tier 3 active ... Firmament Lock ceiling Tier 6"). The facts agree; the pointer names the intermediate file.
- Also at: ossian-kade.md:169.

### LS06-F13 | INFO | cat 7 | maren-cole.md:540, 679, 800 | STRUCTURAL: no
- Quote: "**Group III — Speech and Exchange (L10–L12)**" sits directly under a list item with no blank line; likewise "**Group VI — Practice and Power (L24–L26)**" (679); and "---" (800) sits directly under the "Register coverage tally" paragraph, which makes that paragraph render as a heading.
- Cosmetic markdown only.
- Also at: ossian-kade.md:483, 630, 757, and five blank lines at 920-924 before "## Section 13" (a trace of removed text, harmless).

### LS06-F14 | INFO | cat 7 | maren-cole.md:6 vs _index.md:42 | STRUCTURAL: no
- Quote (file): "**Last Updated:** 2026-12-11"; (index row): "2026-09-29"
- Observation: the file header carries the scrub date; the index row's Last Updated cell does not (Ossian: file 2026-12-11, index row :41 "2026-10-23"). Different things recorded; not scored. Index side is LS01's.

### LS06-F15 | INFO | cat 7 | maren-cole.md:860-869 (11.4) | STRUCTURAL: no
- Observation: the Context Modulation Table uses eight character-specific contexts ("The enthusiasm room", "The Queen's table", "Violence erupting" ...) and not the eight contexts Part 39 line 150 names (alone, with a superior, with a subordinate, with a child, in ceremony, in danger, on another faction's ground, under observation). Ossian's 11.4 (ossian-kade.md:824-833) does the same. corin-vale.md:837-845 and isolde-farrow.md:811-819 do the same and only yun-ashvale.md follows the standard eight, so this is folder practice. Reported once.

### LS06-F16 | INFO | cat 7 | ossian-kade.md:913 | STRUCTURAL: no
- Quote: "Author ruling, 2026-10-23 (planned off-register act, Part 39 Rule 39.40.2.4): `[KEEP PROFILE]` on a statement of what he himself will do"
- Observation: a kept author ruling on a planned act (Chapter Spec 1.1.1.009, Area 06). The spec still plans it (chapter-009-spec.md:789, 1065), so the line is lawful under the clean-slate "keep every ruling and its date" rule. Listed for the author because the ruling was made at a Check #21 that arose from a drafted Area, and the same spec line (1065) says the act "still goes to Check #21 at Gate 1 with the Area": a future Gate 1 will meet a retained ruling and a spec that still sends it to Check #21. The index (_index.md:41, 346) repeats the ruling.

### LS06-F17 | INFO | cat 7 | ossian-kade.md:208 | STRUCTURAL: no
- Quote: "(KEPT — borderline, office-structure-derived, not prose-derived: prior flagged inference of integration-over-separation emphasis"
- Observation: a "KEPT" tag sits inside Section 4 between fields while Operational Belief reads "Not yet established". Lines 575, 642 and 847 cite it as "the §4 KEPT integration inference", so it is a deliberate record of an unconfirmed inference and not a stray scrub note; only the form (a parenthetical between fields) differs from the template.

### LS06-F18 | INFO | cat 7 | ossian-kade.md:870 | STRUCTURAL: no
- Quote: "| Temporary | `[ASKED]` |"
- Observation: the 11.6 row 3 Reversion-condition cell holds only a provenance tag. The Section 12 row P3 (:905) carries "none pre-declared; Check #21", and Maren's row 3 cell has full text. Nothing is lost (P3 supplies it); cannot tell original from scrub.

## Checks that passed (evidence)

- Both files: 13 sections present, in template order, B/L marks match the template (Sections 1 B; 10, 12, 13 L; the rest B/L); header block complete (Governing Canon Parts, Ledger Type Tier A, First Area Appearance "Not yet established — to be defined in prose", Last Updated, Ledger Version). Section 14 absent (F05).
- Both: Section 10 Canon Events Log is the header row only. Section 13 every field "none recorded at story start", wound table keeps its header. Sections 5, 6, 8 hold story-start values. Section 9 Survival Status Active, Tier A.
- Both: 11.1 register 291 `B39-L..` lines (Grep count 291 each). Tally lines agree: Maren ASKED 15 / DERIVED 244 / N-A 32 (Grep 15, 244, 32); Ossian ASKED 16 / DERIVED 243 / N-A 32 (Grep 16, 243, 32). Layer sums re-added to 291 for both and per-Layer counts spot-checked for Maren L01-L36. Maren has 12 `[SIGNATURE]` lines matching 11.2 (10 Layers, 2 immutable); Ossian has 12 `[SIGNATURE]` lines matching 11.2 (11 Layers, 2 immutable) and every "provenance at 11.2 row n" pointer lands on the right row. 11.6 Conditional Drift Map: Maren 7 rows (six usual plus the arc-planned friendship), Ossian 6 rows, template header both.
- Both: Section 3 Manual Kit agrees with the Manual Ledger: characters.csv row `MRC` (Maren, Ruler L1 High, no kit rows) and row `OSK` (Ossian, Ruler L2 Mid, kit rows MAN-BAS-SAB-012 and MAN-INT-SAB-007 in character-kits.csv); `ledger-manuals/eligibility-rules.md` exists. Section 2 realm, CA and TA agree with those CSV realm cells.
- Both: cross-references verified by Grep or targeted read: AZS §7.2, §7.3, §7.4, §7.5, §7.6, §7.7, §7.8, §7.10, §7.11, A16.2, A16.3.x, A16.4, A16.4a, A16.5, A16.6 and A16.8 open items 1, 5, 6, 7, 8, 13, 14 exist and say what is cited; names Voss, Marrow, Fell, Holt, Cog, Ashvale, Kade, Cole and Farrow exist in AZS and as files in ledger-character-side; varys.md (§7, §11.4a) and valia.md exist in ledger-character-hero; edran-voss.md, selene-marrow.md and isolde-farrow.md §1/§2/§7 exist; azure-sky-military.md exists. The Northern Accord, the Twin Host (last mobilised "three generations ago") and the Regency order (Cole first, Kade second; AZS:121, 168) agree with both Section 9 texts and with `_index.md`.
- Part 3 facts (cultivation-power-and-lifespan-law): ladder Senior → Warrior → Champion → Ruler → Monarch (:83), 36 discrete positions per realm (:166), Ruler 30 on the table (:710), Heavenly Scale Grade 4 Silver Peak, Mortal Tier 2: Ruler (:789). Part 31 reference ranges 20%-40% / 15%-35% (synergy-cultivation-technology-law:1525), Rules 21.1.2 and 21.14.1. Part 25/16 Stratum 2 (society-culture-and-social-law:264; character-what-is-a-character-law:99). Part 29 Rules 29.4.4.1/1a/2/3/4, P29-13.1, P29-13.2.1, P29-13.7.3, P29-13.8.1-4, U-4 exist; Part 39 Rules 39.2.3.1/2, 39.3.3.3/5, 39.12.1.2, 39.17.1.1, 39.18.1.2, 39.22.1.1, 39.23.1.2, 39.31.1.3, 39.35.1.1/3, 39.37.1.2, 39.38.1.3, 39.40.2.2/4, 39.42.4.1, 39.42.5.2, 39.42.5.3 and Standard N39-2 exist; Areas 39, 42, 49 are the L35 retirement, the Drift Map and the Amendment Protocol. Part 37 Area 5 (SKILL.md:2292) maps "author will supply" and AUTHOR-PENDING to OPEN-AUTHOR, so the legacy wordings in both files are lawful until next touch.
- Index rows (_index.md:41-42, 112-113, 346, 382-383, 457-458) agree with the files on name, Tier A, file name, first appearance, CS%/TS% "Not yet established", Narrative Function, regency order, 36/36 and 12/12, drift-map counts (Maren 7/6, Ossian 6/6), address block "complete" and the Lore (Depth-Test) rows; disagreements are F09 and F14.
- AL-6: no forbidden realm term. AL-8: "Ruler Level 1 High" and "Ruler Level 2 Mid" are lawful Part 3 stages; Tier A side characters, Survival Status Active, no monster. AL-10: Lore Completeness is carried by the index Depth-Test table (_index.md:457-458); the template 2.1 has no separate Lore section, and Part 28 Area 17.2 says side characters follow the Part 19 tier schema.
- `ledger-character-side/wulfric-rask.md` is a pointer stub ("MOVED (pointer stub; no record is kept here)") and the villain folder holds the file, so no duplicate canonical file.

## FOR ANOTHER INSTANCE

- azure-sky-kingdom-state.md:280 cites "(§7.11)" for "the upkeep is taught as a condition of the object, not as an instruction"; §7.11 (212-225) has no such text and "beam-off-its-edges" occurs only at :280. AZS owner.
- selene-marrow.md:578 repeats the "condition-not-instruction ... AZS §7.11" citation and selene-marrow.md:816 has Owed Beats "none recorded" (same as F06).
- `_index.md:344` (item 9, F09), `_index.md:41` and `:346` embed the 2026-10-23 [KEEP PROFILE] ruling in Status and the open-items table (F16), `_index.md:42` Last Updated cell (F14). LS01.
- Twelve side files lack Section 14 (F05); each owning instance may report the same root cause.

READ IN FULL: E:\Code\saga-repo\.claude\story-memory\ledger-character-side\maren-cole.md (975 lines)
READ IN FULL: E:\Code\saga-repo\.claude\story-memory\ledger-character-side\ossian-kade.md (946 lines)

## Counts

Critical 0 · Major 1 · Minor 10 · Info 7

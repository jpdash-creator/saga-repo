# /run-canon-audit 2026-12-12: instance LH02 log

- **Instance:** LH02
- **Lane:** ALCA Mode B, ledger-facing (section D of the run protocol)
- **Category:** 7 (Ledgers and specs)
- **Date:** 2026-12-12
- **File group (each read in full), under `.claude/story-memory/ledger-character-hero/`:**
  1. `aegon.md` (1195 lines)
  2. `varya.md` (1093 lines)
- **Templates:** `skills/ledger-schema-law/SKILL.md` 2.3 Hero (lines 406-441) with 2.1 Side Character (lines 114-383); Part 39 Area 41 (`skills/character-behavioral-synthesis-law/SKILL.md` lines 5801-6028) for Sections 11 and 12.
- **Mode:** read-only. This log is the only file written.

## Read set (guardrails and templates)

Read in full: `run-canon-audit-protocol.md`; `guardrails/_index.md`; `guardrails/audit/guardrail-canon-scorecard.md`;
`guardrails/audit/guardrail-alca.md`; `guardrails/ledger/guardrail-ledger-schema-law.md`;
`guardrails/ledger/guardrail-ledger-update-law.md`; `guardrails/authority/guardrail-prohibited-creative-acts.md`;
`commands/clean-slate.md`. Templates read in full: `skills/ledger-schema-law/SKILL.md` lines 1-441 (Area 1, 2.1 Side
Character, 2.2 Villain, 2.3 Hero); `skills/character-behavioral-synthesis-law/SKILL.md` lines 5801-6028 (Part 39 Area 41).
Targeted reads and Greps (cross-reference verification only): folder `_index.md` rows 29-39, 44-134 (Aegon and Varya rows and pending table);
`ledger-worlds-calendar/_index.md` Birth Years table (lines 146-157), month rows 92-93, lines 17 and 159;
`skills/character-hero-law/SKILL.md` lines 98-143 (Co-Equal Protagonist Law, Rules 17.1.6.1 to 17.1.6.7);
`skills/character-what-is-a-character-law/SKILL.md` lines 655-663 and 707-716 (Part 16 Area 16.1 and 16.5);
Part 29 Rule 29.2.1.1c (`narration-dialogue-and-social-interaction-law` line 17), Area 13 and 16 headings, 14.5;
Part 30 (`narration-novel-macro-story-law`) lines 147-182, 308-312, 355-358; Part 42 Rule 42.11.7.1 and Area 7 heading;
Part 3 stage list and Meridian Root spectrum; Part 4 grades and affinity tables; Part 39 Rules 39.30.1.1, 39.42.4.1 and the L34 and L30 code tables;
`gale-kingdom-state.md` (headings, line 155, head note 212-226, G16 anchors); faction, location and kingdom-state files named in the two heroes' cross-references (existence, anchors).

## Findings

One root cause is one finding. IDs run across both files. "Also at" lists the other places. Counts at the end of this section.

### MAJOR

- **LH02-F01 | MAJOR | cat 7 | aegon.md:150 | STRUCTURAL: no**
  Quote: "Aegon is designated a MAIN primary protagonist of the entire Starward Saga."
  Wrong: ledger text puts a primacy label on a hero. Part 17 Rule 17.1.6.1 bars "MAIN" and "Primary" labels in any ledger file and Rule 17.1.6.7
  makes the strings "MAIN Protagonist" and "Primary Protagonist" applied to a hero an AL-8 FAIL. Each file contradicts itself: aegon.md:4 reads
  "Hero — Co-Equal Protagonist" and aegon.md:1068 "co-equal protagonist"; varya.md:4 and varya.md:508 ("one of eight co-equal protagonists") say the same.
  Why Major and not Critical: Part 17 outranks the ledger line, so the two authorities do not deadlock; the label would at worst bias POV weighting.
  Also at: varya.md:155 "Varya is designated THE MAIN primary protagonist of the entire Starward Saga series. Her journey is the central spine of the saga";
  varya.md:172 "aligns with her status as THE MAIN protagonist"; varya.md:500 "is the central arc of the entire Starward Saga".
  Outside the group (Grep, for the owners of those files): hercules.md:197 and 256, bison.md:219.

- **LH02-F02 | MAJOR | cat 7 | aegon.md:144 | STRUCTURAL: no**
  Quote: "contractions are now lawful in this character's dialogue (Part 29 Rule 29.2.1.1c as amended) and stay barred in narration"
  Wrong: the Canon Amendment 2026-10-08 allowance was reversed by the amendment of 2026-10-16. Rule 29.2.1.1c now bars contractions in narration and in dialogue
  (`skills/narration-dialogue-and-social-interaction-law/SKILL.md` line 17; `guardrails/_index.md` plain-language row; Gate 1 Check #4 blocks). The note sits in the field that
  governs his speech, tells a later agent its example line "may use contractions", and follows the sentence "contractions are categorically prohibited". A drafter who trusts it breaks a blocking check.
  Also at: varya.md:136 ("SUPERSEDED FOR DIALOGUE. Contractions are now lawful in Varya's dialogue"), which varya.md:137 then contradicts in the same block ("no contractions, in dialogue or in prose, for any speaker").
  Outside the group (Grep, one hit each): hero files aalia.md:107, aeries.md:126, bison.md:211, hercules.md:189, valia.md:153, varys.md:111; side files corin-vale, doran-fell, edran-voss, isolde-farrow, kellan-rothe,
  maren-cole, ossian-kade, tamsin-holt, vaneth, yun-ashvale. 18 files in all (8 hero, 10 side); none in `ledger-character-villain/` or `ledger-character-monster/`.

- **LH02-F03 | MAJOR | cat 7 | aegon.md:353 | STRUCTURAL: no**
  Quote: "Writing an official's line as *"Your Majesty"* is a **CRITICAL** error class."
  Wrong: the author ruling of 2026-10-18 (`ledger-people-society-faction/gale-kingdom-state.md` lines 214-222) says Gale people say "Your Majesty" to either sovereign in public, that the Gale spoken acknowledgment,
  wind-names as address, "Wind-Crown" and "Storm-Counsel" "are not used", and that "The ruling supersedes the ledger text where they differ". aegon.md still presents the superseded system as live with no supersession note:
  line 353 (officials say "Wind-Crown, I stand in hearing"), the Depth block (415-422), "6A HE IS SPOKEN FOR" (426-469, an acknowledgment procedure) and Error list rows 4, 7, 8, 9, 11 and 12 (495-503, CRITICAL for anything
  the ruling sets aside). Two readings that cannot both be followed; the ruling wins by its own words, but a drafter reading only this file is steered wrongly.
  Known to the owner: `_index.md` line 78 says these aegon.md lines "are not yet rewritten". Still open, so reported. (The wind-name text outside address, which the ruling leaves standing, is not charged.)

### MINOR

- **LH02-F04 | MINOR | cat 7 | aegon.md:612 | STRUCTURAL: no**
  Quote: "Part 16 Area 16.5's cross-part interface table, which lists Varya and Aegon as YC-2, is a defect to be amended"
  Wrong: the defect no longer exists. `skills/character-what-is-a-character-law/SKILL.md` line 711 (the Area 16.5 table) now reads "Varya, Aegon = YC-1 at Phase 1 open, crossing to YC-2 at age 12 mid-Phase",
  and line 657 says a table that disagrees with Rule 16.16.1.1 "is defective and yields to it". Stale; steers nothing because both readings land on Area 16.1. Also at: aegon.md:925.

- **LH02-F05 | MINOR | cat 7 | aegon.md:689 | STRUCTURAL: no**
  Quote: `§9 "he trails Varya by exactly one sub-level at Phase 1 close"`
  Wrong: quoted passages of Sections 1 and 9 that exist nowhere in the file (Grep). §9 "he trails Varya by exactly one sub-level at Phase 1 close" (689, 859, 965); §9 the "complementary dynamic" (751, 835);
  §1 "a strong contrast to Varya's balanced profile" (855); §1 "Dragon-Human Hybrid (tri-form capable — can shift between human form, dragon-human hybrid form, and full dragon form)" and §1 "whether a child can access all three forms
  is not yet confirmed in prose" (953). Scrub damage or older text. The facts they point at are true elsewhere (end-state blocks, §1 Species line), so the lines still read, but each "(from: ...)" evidence quote points at nothing.

- **LH02-F06 | MINOR | cat 7 | aegon.md:1078 | STRUCTURAL: no**
  Quote: "Prince Aegon is one of its **five bound members**"
  Wrong: `ledger-people-society-faction/gale-kingdom-state.md:155` lists seven bound members (Aeries, Aalia, Aegon, Brannic Ost, Vaneth, Gunnar Stavik, Magnus Dalsen; Stavik and Dalsen bound by their own registrations of 2026-10-22). Stale count.

- **LH02-F07 | MINOR | cat 7 | aegon.md:1037 | STRUCTURAL: no**
  Quote: `| Rule | Code | Not yet established in prose |`
  Wrong: Part 39 Area 41.1 gives the 11.3a table as `| Rule | Code | Shown in Area |`, and the block's own intro line (aegon.md:1035) says "shown in Area NN or OPEN". The third column header was renamed (scrub change), so a Gate 2 writer
  would enter an Area reference under a column called "Not yet established in prose". Also at: varya.md:954, and varya.md:959 where the fourth row's cell reads "Not yet established in prose" while rows 1 to 3 read "OPEN".
  Outside the group (Grep): aalia.md:943, aeries.md:914, bison.md:1079, hercules.md:995, valia.md:1033, varys.md:1001. All eight hero files carry the renamed header.

- **LH02-F08 | MINOR | cat 7 | aegon.md:120 | STRUCTURAL: no**
  Quote: "A PROPOSAL, NOT A LOCK. Flagged for author confirmation at Gate 1 Check #21 and not author-locked until the author rules it."
  Wrong: open flags in this file with no row in the "Pending author confirmations" table of `_index.md` (rows 54, 69 and 72 carry the equivalent element-7 drop-depth proposal for Varys, Hercules and Bison, and row 64 records Aalia's as closed; Aegon has only rows 65 and 66).
  Missing: Section 1 element 8, the drop-depth proposal (line 120); item 4, "UNREGISTERED, AND RAISED FOR THE AUTHOR" (line 131); the speech-register half of `B39-L19-INGROUP-01`, "requires an author ruling" (line 138).
  `/status` lists that table, so the owed rulings are invisible there. Nothing is blocked ("the proposal governs"). The index is LH01's file; reported here because the flags are in this file. varya.md carries no equivalent open flag not already in rows 60 and 61.

- **LH02-F09 | MINOR | cat 7 | varya.md:893 | STRUCTURAL: no**
  Quote: "six of her twelve origins are unknown to her, which is itself characteristic"
  Wrong: the 11.2 table (lines 912-923) gives `L34-KNOWN-03` ("Does not know it", Part 39 table line 5647) to seven of the twelve rows (1, 3, 4, 5, 7, 10, 12), not six. Stale count.

- **LH02-F10 | MINOR | cat 7 | varya.md:1004 | STRUCTURAL: no**
  Quote: "Six usual entries (Part 39 Rule 39.42.4.1) plus three arc-specific."
  Wrong: the Conditional Drift Map (1006-1016) has no row for the Mortal Tier 1 to Mortal Tier 2 crossing (the Second Awakening in Section 6) and none for the loss of her most significant registered relationship (it has "Loss of a future mentor"
  instead). Part 37 Area 2.3 says 11.6 "must carry an entry for every realm crossing and age-band crossing" on the locked trajectory; Rule 39.30.1.1 names that step a crossing; Rule 39.42.4.1 items 4 and 6 name both.
  Aegon's map has both. Why Minor: Rule 39.42.4.1 says a missing entry "is shown at Check #20 as information" and the unmapped trigger is handled by Check #21 when it fires. The map is Baseline (B), so a row is added only on the author's word.

- **LH02-F11 | MINOR | cat 7 | varya.md:302 | STRUCTURAL: no**
  Quote: "Kingdom-specific formal title — **Negotiable Canon; to be established in prose when first public-court scene requires it.**"
  Wrong: the Locked block still reads the slot as unfilled, while author ruling 1 filled it ("Your Majesty": varya.md:54, 322, 342). Line 322 reconciles it in words ("ONE SLOT THEY CARRY AS UNFILLED IS FILLED BY AUTHOR RULING") and the block is
  deliberately not re-authored, but `guardrail-ledger-update-law.md` says a field reading "Negotiable Canon, to be established in prose" is valid only when the author has not given guidance. aegon.md:299, the same slot, was updated.

- **LH02-F12 | MINOR | cat 7 | varya.md:295 | STRUCTURAL: no**
  Quote: "**Governing Law:** Part 29 Area 13 (Relational Address and Respect Law)."
  Wrong: Part 29 Area 13 is "Dialogue Narration Standards"; the Relational Address and Respect Law is Area 16 (`narration-dialogue-and-social-interaction-law` lines 529 and 645). Same mis-cite at varya.md:293, 314, 980 and 986.
  Line 320 explains it as the older numbering (internal subsections are still §13.x) and the folder index calls the earlier block "Part 29 Area 13", so it is a known legacy label; aegon.md uses Area 16.

- **LH02-F13 | MINOR | cat 7 | varya.md:471 | STRUCTURAL: no**
  Quote: "the Peg Room (cross-ref: ledger-worlds-location/peg-room.md), which the first Area shows as plainly hers"
  Wrong: clean-slate residue in wording. The text reads as a record of a written Area ("the first Area shows", "the Area states no rule", the heading "Objects shown in her workroom" at 472, "The first Area to show her in a working place states no rule" at 998),
  but the story is unwritten. The facts are lawful to keep (Chapter Spec 1.1.1.001 plans the Peg Room in Area 03 with "no rule stated"); only the provenance should read as plan. Steers little.

- **LH02-F14 | MINOR | cat 7 | varya.md:131 | STRUCTURAL: no**
  Quote: "`B39-L30-CROSS-07` registers her band crossing as **driven by a cultivation event rather than by age.**"
  Wrong: the sentence says the Part 16 young-character band moves on a cultivation event ("Her MHDAI band moves on her birthday; her Part 39 age-band moves on her Awakening", same line; also varya.md:865
  "Part 30 §1.3.2a: her band crossings track her Awakenings, not her birthdays"). Part 16 Rule 16.16.1.1 (`character-what-is-a-character-law` line 659) and the Area 16 note at line 657 fix YC-1 to YC-2 at age 12, Rule 16.16.1.2 (line 661) says "Cultivation power does not override developmental governance",
  and Part 30 has no band, birthday or YC text (Grep) for the cited derivation. `B39-L30-CROSS-07` is a lawful Part 39 catalog value (line 5208), so the registration stands; the claim about the Part 16 band does not.
  Why Minor and not Major: Part 16 says any disagreeing cross-reference yields to it, so the conflict resolves without the author; borderline Major because "ledger beats prose" could carry the wrong trigger into a draft.

### INFO

- **LH02-F15 | INFO | cat 7 | aegon.md and varya.md, Sections 1, 2, 3, 5, 6, 7, 8, 9, 14**
  Hero-only fields of Part 37 Area 2.3 that both files lack (lawful until next touch: "A field the hero file lacks is added when the hero is next touched at Gate 2, with OPEN-AREA"; Grep confirms none present in either file):
  S1 Lifespan Stage, Presence; S2 Realm History, WU Class; S3 Combat Power Estimate, Primary Combat Style, Fusion Moves, Notable Techniques, Combat Weaknesses, Peak Performance Conditions;
  S5 Psychological Baseline Health, Resolved Wounds, Heart Status, PIS Event History, Current Psychological State, Psychological Combat Modifier; S6 Consequence History, Outstanding Debts, Relational Consequence Map;
  S7 Allies in two groups, Enemies, Significant Others, Relationship History, and the Trust Capital word on each Allies and Antagonists line; S8 Treasury and Wealth; S9 Current Stakes, Surviving Catalyst Events; S14 the "Reset note" line.
  Every other template field, all fourteen sections, the Part 39 Section 11 blocks 11.1 to 11.7 (with 11.3a and 11.4a), Section 12 and Section 13 are present, in order, with tables whole and headers intact.

- **LH02-F16 | INFO | cat 7 | aegon.md:553, 1078, 1152, 1191; varya.md:494, 572, 1088**
  Retained author-ruling notes whose wording keeps audit or scene detail (clean-slate Keep rule: keep what was ruled, drop the account of the audit it arose in; listed for the author, not a defect to remove):
  aegon.md:553 "dropped on the checker's advice because the cells are timeless"; aegon.md:1078 "this clause read "still pending" until then"; aegon.md:1152 "the one stopped foot reads as the registered alarm-stop" (a Check #21 ruling about prose that no longer exists,
  set between the Section 12 tables); aegon.md:1191 and varya.md:1088 Evolution Entry 1 (Area Ref reads "not yet shown", correct for an unwritten story; the "Becomes" cells name scene detail, "borrowed from another child's even breath" and "copied as a child from her mother's count at a bedside",
  matching each other); varya.md:494 and 572 name the retained Chapter Spec rounds. All are author rulings or plan references.

- **LH02-F17 | INFO | cat 7 | aegon.md:8, 20; varya.md:8-9, 278, 553, 889**
  Cosmetics: `**Also On-Page (continued):**` is an extra header line the hero template does not carry (aegon 1, varya 2, all `Not yet established`); aegon.md:20 has unbalanced emphasis markers
  ("...Part 41 Area 8)**(Age at Story Start above stands as the age at the start of the story.)*"); varya.md:553 runs two fields together ("...≤3 per Layer**Age-Band Note:** Varya is 8"); varya.md:889 puts a stray bullet "Last revised: 2026-08-23" inside the L33 register group
  (the real one is at 1030); varya.md:278 labels the line "Tier B/C side-characters" and then says "both Tier D rows".

COUNTS: Critical 0 · Major 3 · Minor 11 · Info 3.

## Per-file record

### aegon.md (read in full, 1195 lines)

Findings: F01 (150), F02 (144), F03 (353 and 415-503), F04 (612, 925), F05 (689, 751, 835, 855, 859, 953, 965), F06 (1078), F07 (1037), F08 (120, 131, 138), F15, F16 (553, 1078, 1152, 1191), F17 (8, 20).

Passed for aegon.md: forbidden realm vocabulary (ten terms, case-insensitive Grep, no hit; "nascent/forming" at 222 is a plain adjective); clean-slate residue Grep (`Gate 2`, `Gate 1`, `as-built`, `rollback`, `(Ref: 1.`, `WRITTEN`, `DRAFTED`, `COMPLETED`,
`Last Sync`, `on page`, `the page`, `established in`, `Area block`, `Chapter [0-9]`, `1.1.1.`, `first shown`, `synced`): every hit is a rule, a schema label ("Paid on the page at: not yet", "written at Gate 2 by the Post-Write Ledger Update") or a plan reference to a Chapter Spec that exists on disk
(1.1.1.004); Sections 10 and 12 tables empty to headers; Section 13 reads `none recorded at story start` in every field; Section 9 `Survival Status: Active`, `Struggle Tiers Faced: none recorded`, setups all `Status: open`; First Area Appearance, First On-Page and Also On-Page all `Not yet established`;
birth year 1238, Sorvelle Day 10, `1247.5.10 / PD 132` agree with the calendar Birth Years table, month row (Sorvelle PD 123 to 158; 123 + 9 = 132) and Part 41 Rule 41.8.1.2; age 8 on Phase Day 1; end-state Senior L6 Mid and age 8 to 17 (8 + 9) agree with Part 30 lines 149 and 176;
folder `_index.md` row 36 agrees (CS 5% latent 70% CA, TS 5% latent 40% TA, current level, end-state, v1.0 P39 REGISTERED, 2026-12-11, Motive Seed 2026-10-17; Total Entries 8); registry rows 102 and 127: 300 register lines (Grep count 300), 14 Signatures over 7 Layers (11.2 table, spread check), 7 immutables (11.2, line 611, line 941, Section 12), 9 drift rows; pending rows 65 and 66 point at real sections;
realm and stage terms lawful (Part 3: Mortal Tier 1 eight stages, Qi Touch, Senior Level; Part 4: Keen grade 3, Heavenly Root, Sovereignty ceiling Level 8, Darkness); Part 6 and Part 42 pointers exist (Rule 42.11.7.1: Varya and Aegon none; Area 7; Area 15 Amendment 4; characters.csv holds AEG, character-kits.csv has no AEG row, so "no kit row" is true);
cross-references that exist and say what is claimed (35 of 35 spot-checked): gale-kingdom-state.md G16.1.1, 1.6, 1.8, 2.5, 2.7, 2.8, 2.11, 7.2, 7.5, 7.7, 7.8 and the Collective Behavior Code with Aegon bound; gale-kingdom-military.md 6.11; gale-kingdom.md 5.13 (quote matches); aerie-palace.md (THE OPEN EDGE, registered 2026-10-18); azure-sky-kingdom.md 5.4;
the eight Tier D schoolmates and teachers in `ledger-character-side/_index.md` (8 of 8); Azorion, Azure Sky Palace, Sapphire Ascent Academy in the location index; aeries.md codes L20-SEAL-01, L18-FORM-04, L01-HANDS-07, L16-TRANSMIT-04, L16-UNMEANT-99, L23-ANIMAL-99 (6 of 6) and aalia.md L16-CORRECT-05, L16-PHYS-05 (2 of 2); Part 30 arc vector "The Hidden Dragon Stirs" (line 358).

READ IN FULL: E:\Code\saga-repo\.claude\story-memory\ledger-character-hero\aegon.md (1195 lines)

### varya.md (read in full, 1093 lines)

Findings: F01 (155, 172, 500), F02 (136), F07 (954, 959), F09 (893), F10 (1004), F11 (302), F12 (295, 293, 314, 980, 986), F13 (471, 472, 998), F14 (131, 865), F15, F16 (494, 572, 1088), F17 (8, 9, 278, 553, 889).

Passed for varya.md: forbidden realm vocabulary (no hit); clean-slate residue Grep (same terms as above; hits are rules, schema labels or plan references to Chapter Specs 1.1.1.001 and 1.1.1.007, both on disk); Sections 10 and 12 tables empty to headers; Section 13 `none recorded at story start`; Section 9 end-state blocks, Motive Seed `[ASKED]` (2026-10-05), setups all `Status: open`; "Accumulated Consequence Weight: Baseline — no Area written yet" is the story-start state;
birth year 1238, Arvelle Day 6, `1247.4.6 / PD 98` agree with the calendar table (Arvelle PD 93 to 122; 93 + 5 = 98); end-state Senior L6 High and age 8 to 17 agree with Part 30 lines 147 and 173; folder `_index.md` row 33 agrees (CS 5% latent 70% CA, TS 5% latent 75% TA, v1.0, 2026-12-11); registry row 99: 294 register lines (Grep count 294), 12 Signatures over 9 Layers (line 553 and 11.2), 8 immutables (11.2 rows 1 to 8, line 868, Section 12), 9 drift rows ("Six usual plus three arc-specific");
pending rows 60 and 61 match lines 133 and 289 and 363; cross-references that exist: azure-sky-kingdom-state.md (A16.1 to A16.8, Collective Behavior Code with Varya bound, THE FORMS ARE KEPT, "and if it came tomorrow"), azure-sky-military.md, nine-halls.md (6.1b, 6.5 item 14), azure-sky-palace.md, peg-room.md, Part 29 14.5 "Varya Canonical MHDAI Profile" (line 1171),
Part 30 arc vector "The Latent Becomes Real" (line 355), Healer Thaxter and Healer Norcott and the six classmates and two teachers as Tier D rows in the side index, Aster House in the location index; Part 3 Void Root sits in the Refined Spectrum (line 1219 before the Transcendent Spectrum at 1228); Part 4 Profound is grade 4.

READ IN FULL: E:\Code\saga-repo\.claude\story-memory\ledger-character-hero\varya.md (1093 lines)

## FOR ANOTHER INSTANCE

- LH01 (folder index): `_index.md` line 78 admits aeries.md, aalia.md and aegon.md Section 7 lines are superseded by the 2026-10-18 ruling and "not yet rewritten"; the pending table has no rows for the three Aegon flags of F08.
- Hero files outside this group: hercules.md:197, 256 and bison.md:219 ("MAIN"/"PRIMARY" protagonist labels, F01); the stale contraction note at aalia.md:107, aeries.md:126, bison.md:211, hercules.md:189, valia.md:153, varys.md:111 (F02); the renamed 11.3a header in six files (F07).
- Side-character instance: stale contraction note in ten `ledger-character-side/` files (F02).
- Skill instance for Parts 37 and 39: Part 39 Area 41.1 (line 5862) says "Part 37 Area 2.1 carries the same columns" for the four L34 columns of the Signature table, but Part 37 Area 2.1's 11.2 table (SKILL.md line 293) has five columns (`# | Code | Behavior | Origin (L34) | Immutable?`); the hero files follow Part 37.

## NOT READ

None. Both files of the group were read from first line to last.

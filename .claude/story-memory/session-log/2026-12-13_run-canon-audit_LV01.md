# /run-canon-audit 2026-12-13 (second run): instance LV01 log

- **Instance:** LV01
- **Lane:** ALCA Mode B, ledger-facing (section D of the run protocol)
- **Category:** 7 (Ledgers and specs)
- **Date:** 2026-12-13
- **Mode:** read-only. This file is the only file written.
- **File group (under `E:\Code\saga-repo\.claude\story-memory\`):**
  - `ledger-character-villain\`: `_index.md`, `osgar-brack.md`, `the-man.md`, `the-veiled-party.md`, `wulfric-rask.md`
  - `ledger-character-monster\`: `_index.md`, `bone-fox-kind.md`, `crag-buck-kind.md`, `gloam-wolf-kind.md`, `hart-bear-kind.md`, `hook-wing-kind.md`, `wood-raven-kind.md`
- **Templates:** 2.1, 2.2, 2.11, 3.10
- **Result:** 0 Critical, 1 Major, 7 Minor, 4 Info. Nothing unread.

## Read record

READ IN FULL: ledger-character-villain/_index.md (179 lines)
READ IN FULL: ledger-character-villain/wulfric-rask.md (564 lines, two chunks)
READ IN FULL: ledger-character-villain/the-man.md (455 lines)
READ IN FULL: ledger-character-villain/osgar-brack.md (270 lines)
READ IN FULL: ledger-character-villain/the-veiled-party.md (513 lines)
READ IN FULL: ledger-character-monster/_index.md (154 lines)
READ IN FULL: ledger-character-monster/bone-fox-kind.md (168 lines)
READ IN FULL: ledger-character-monster/crag-buck-kind.md (168 lines)
READ IN FULL: ledger-character-monster/gloam-wolf-kind.md (170 lines)
READ IN FULL: ledger-character-monster/hart-bear-kind.md (170 lines)
READ IN FULL: ledger-character-monster/hook-wing-kind.md (168 lines)
READ IN FULL: ledger-character-monster/wood-raven-kind.md (168 lines)

Also read in full for the run: guardrails `_index.md`, canon-scorecard, ALCA, ledger-schema-law, ledger-update-law, prohibited-creative-acts; `commands/clean-slate.md`; base protocol.

## Findings

### LV01-F01 | Major | category 7 | STRUCTURAL: yes (the same sentence sits in Part 37 Area 2.2)
`ledger-character-villain/_index.md:121`
Quote: "completed **before that character's second acting appearance** — not before the first, because the first is what establishes them."
What is wrong: Part 39 Rule 39.4.3.1 (skill lines 298-300) requires registration before a character acts or speaks, and says "A Hero, Villain, Tier A or Tier B person always takes Route 1". The index's own line 129 says the same as 39.4.3.1, so the file contradicts itself. The cited Rule 39.4.3.4 (line 338) does not say "second acting appearance"; it says "when the author directs". An agent following line 121 could draft an unregistered villain.
Also at: `skills/ledger-schema-law/SKILL.md:400` (another instance's file). Not charged: the Veiled Party's own "before its second acting appearance", which the file records as the author's direction.

### LV01-F02 | Minor | STRUCTURAL: no
`ledger-character-villain/_index.md:67`
Quote: "a Tier C single-scene person is exempt from Rule 29.4.4.1 prosodic registration"
What is wrong: Hadric Stoll is not single-scene (planned in Chapter Specs 003, 005 and 009). Rule 29.4.4.1 covers any named character slated to speak in more than one Area and lists "villains". No prosodic determinant is registered for him, here or as the row annotation of Part 37 Area 2.11. Minor and not Major because the rule's list ("villains, and Tier A and Tier B side characters") can be read as leaving Tier C out.

### LV01-F03 | Minor | STRUCTURAL: no
`ledger-character-monster/bone-fox-kind.md:153-156`
Quote: "**Kind level:** Active. No wound or mark is recorded for the Kind."
What is wrong: Section 13 lacks the detailed form of Part 37 Area 3.10 (emotional/temper, mental, physical, metaphysical lines and the wounds table). Minor, not Major: a Kind holds no condition yet, so nothing is lost.
Also at: crag-buck:153, gloam-wolf:155, hart-bear:155, hook-wing:153, wood-raven:153. Section 14 of the same six files also shortens the column labels ("Date", "Kind", "Ruled by") of the template.

### LV01-F04 | Minor | STRUCTURAL: no
`ledger-character-monster/_index.md:41`
Quote: "`see the Kind file` for a Tier A or B Kind or any Kind that has a file"
What is wrong: all six rows (lines 66-71) are Tier C Kinds with files and hold the six-trait line, which follows Part 37 Area 2.11 ("a Tier D Kind that has a file"). The index note disagrees with Part 37 and with its own rows.

### LV01-F05 | Minor | STRUCTURAL: no
`ledger-character-monster/_index.md:12`
Quote: "The first Kinds come with the Phase 1 plan"
What is wrong: stale future wording; the same paragraph states that six Kinds are already registered from Chapter Spec 1.1.1.006.

### LV01-F06 | Minor | STRUCTURAL: no
`ledger-character-villain/_index.md:166`
Quote: "Post-Part 18 Area 1.5 villain redemption arcs require a formal Canon amendment before ledger rewriting."
What is wrong: garbled ("Post-Part 18 Area 1.5"), and it adds a Canon Amendment that neither Part 28 Area 17.5 (which allows "amendment or Post-Write Audit finding") nor Part 18 Area 1.5 (Rule 18.1.5.7, a converted villain exits the ledger) asks for.

### LV01-F07 | Minor | STRUCTURAL: no
`ledger-character-villain/wulfric-rask.md:19`
Quote: "run 2026-10-08 against the `.claude` tree and the written Chapters: no hit."
What is wrong: clean-slate residue (the story is unwritten). Also at: wulfric-rask.md:563, the changelog lists "Section 10 (a new row)" though Section 10 now holds no row. Steers nothing.

### LV01-F08 | Minor | STRUCTURAL: no
`ledger-character-villain/_index.md:67`
Evidence: `ledger-named-moves/_index.md:91` names "`ledger-character-villain/_index.md` (Tier C Side Villains registry, Hadric Stoll)" as the user of ***Staticsnatch***; a Grep of the villain folder finds no "Staticsnatch".
What is wrong: the named user's entry holds no move or manual pointer back (Part 6 Rule 6.5.2). Also at: register rows 89 and 90, which point at the Tier D rows (lines 75-78); only Alwin Lorne's descriptor names ***Rubble Axefall***. Minor: Tier C and D entries have no Section 3 registry to hold a move block.

### Info
- LV01-I01: `ledger-character-villain/_index.md:139` (and 177) the Veiled Party's registry and lore rows read "held in its own file" with no counts, unlike the other rows (the file gives 14 of 36 Layers, 63 of 291, 4 of 12 Signatures).
- LV01-I02: `ledger-character-monster/_index.md:110` the Reserved row's Status "Reserved" is outside the Status set of line 39.
- LV01-I03: `ledger-character-villain/_index.md:135` Hadric Stoll reads REGISTERED with two mandatory-core Layers (L08, L10) `OPEN-AREA`, Due by Chapter 1.1.1.003 Area 02.
- LV01-I04: `ledger-character-villain/osgar-brack.md` Sections 6, 7, 8 and 9 lack several template field lines (for example CSS Debt Summary, Pending Consequence Cascades, Faction Affiliation, Affiliation Bonds, Survival Status, money debts); the lighter-file ruling and the add-at-next-touch rule cover this for now.

## Checks run with no finding
- AL-6: forbidden realm vocabulary Grep over both folders, no hit.
- Coverage tallies of the three Part 39 registrations (Wulfric Rask 92/291, the man 53/291, the Veiled Party 63/291) re-added and they agree with the file headers and the index.
- Six Kind files against Chapter Spec 1.1.1.006 section 5.0b (bands, counts 8/5/2/5/3/5, bodies, six-trait lines) and the location mirror in `skyvein-forest.md`: agree.
- Index totals (villain 10, monster 6): agree with the tables.
- Wulfric Rask against `characters.csv` (WLR), `character-kits.csv`, named-moves rows 92-93, `redhaft-vanguard.md` and the side index pointer (no side file exists): agree.
- Osgar Brack's raid date (Year 1246, Ulenor, Day 8) against the specs: agrees.
- Not verified: the Part 39 catalog text behind each dimension code (sampled rules only); Part 14 Area 4.1 sense ranges and Part 16 Area 2.1 stratum quoted in the villain files.

## FOR ANOTHER INSTANCE
- `skills/ledger-schema-law/SKILL.md:400` says villain registration is completed before the second acting appearance "(Part 39 Rule 39.4.3.4)"; that Rule says "when the author directs", and Rule 39.4.3.1 says before acting.
- `ledger-named-moves/_index.md:89-93` holds full rows for manual-borne moves that only a spec plans (Part 6 Rules 6.5.1a and 6.5.5), First Area "Not yet established".

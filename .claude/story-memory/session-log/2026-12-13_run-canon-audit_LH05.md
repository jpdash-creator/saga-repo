# /run-canon-audit 2026-12-13: instance LH05 log (second run)

- Instance: LH05
- Lane: ALCA Mode B, ledger-facing (section D of the base protocol)
- Category: 7 (Ledgers and specs)
- Date: 2026-12-13
- File group (each read in full, under `.claude/story-memory/ledger-character-hero/`):
  - `valia.md`
  - `varys.md`
- Templates: 2.3 Hero with 2.1 Side Character (Part 37); Sections 11 and 12 per Part 39 Area 41.
- Mode: read-only. The only file written is this log.

## Progress

READ IN FULL: .claude/story-memory/ledger-character-hero/valia.md (1231 lines)
READ IN FULL: .claude/story-memory/ledger-character-hero/varys.md (1201 lines)

## Checks run
- Forbidden realm vocabulary (AL-6): Grep of both files, no hit.
- Clean-slate residue Grep (Gate, on page, WRITTEN, established in, etc.): every hit is a rule, a schema label or a plan reference. Section 10, 12 tables and Section 13 are empty or at story start. No residue finding.
- Template 2.3 / 2.1 fields and Sections 11 to 14: all present.
- Cross-refs verified: calendar birth years (1211, 1213) against ages; Manual Ledger `characters.csv`, `character-kits.csv`, `cultivation/kits.csv`, HEA manual, moves and Azorion row against both Section 3s (agree); named moves register rows exist; cited faction, location and side-character files exist; the 13 bound members of the kingdom code; Part 30 setups table rows.

## Findings

### LH05-F01 | Major | category 7 | STRUCTURAL: no
- `varys.md:781` (also :994, :1063)
- Quote: "eleven years without once asking whether she will climb" (the Open Door Signature, "toward Varya").
- Wrong: Varya is 8 at story start (`varya.md:17`; `varys.md` pair CP and Part 30). Eleven years of conduct toward her is impossible. Eleven years is the platform's tenure (`azure-sky-palace.md:117`), which was carried into the daughter line; :994 says "held as long as the platform". Signature 7 is author-locked, so the fix needs the author.

### LH05-F02 | Major | category 7 | STRUCTURAL: no
- `valia.md:25` (also :642, :865, :1013, :1014)
- Quote: "**realm and affinity** (Ruler Level 1 Mid; Sovereignty — Healing Level 8)"
- Wrong: Level 8 is stated as her current affinity level and as the source of lived conduct. Section 2 (`valia.md:179`) records "ceiling Level 8"; Part 4 Area 1.4 (`cultivation-affinity-heart-and-soul-law/SKILL.md:549-555`) says a recorded level is a ceiling and Levels 7-8 require Core Solidification or Divine. A Ruler (Mortal Tier 2) holds at most 1-3. A drafter or a battle check could use 8.

### LH05-F03 | Minor | category 7 | STRUCTURAL: no
- `valia.md:339` against :340
- Quote: "No term in this register is Establishment-fixed" / "Only \"Madam\" is Establishment-fixed"
- Wrong: two adjacent lines state opposite things about "Madam" (:348 also calls it Locked).

### LH05-F04 | Minor | category 7 | STRUCTURAL: no
- `valia.md:587-589`
- Quote: "Row 10 The Phase Transition event: planted in Sections 7 and 8, paid in Section 8."
- Wrong: the setups-carried block lacks Row 13, the hidden edge, which Part 30 (`narration-novel-macro-story-law/SKILL.md:846`) says the four adult rulers carry, Valia included (:701); `varys.md:584` lists it. Part 30 rows 11 and 12 also name the four rulers and appear in neither file.

### LH05-F05 | Minor | category 7 | STRUCTURAL: no
- `varys.md:807` (also :1078)
- Quote: "§2's near-balanced 70/65 is the payment's receipt"
- Wrong: Section 2 (`varys.md:147-148`) and the hero index record CA 80%, TA 65%. 70 is stale.

### LH05-F06 | Minor | category 7 | STRUCTURAL: no
- `varys.md:160`
- Quote: "all entries above are S-1 Cultivation-Energy or S-5 Weapon-Bonded"
- Wrong: there are no entries above; :159 reads "Not yet established".

### LH05-F07 | Minor | category 7 | STRUCTURAL: no
- `varys.md:785`
- Quote: "Cross-ref `L35-CONVERGE-04`"
- Wrong: Layer L35 is retired; `varys.md:972` reads "[N-A] Layer L35 is retired" and no -04 value exists.

### LH05-F08 | Minor | category 7 | STRUCTURAL: no
- `varys.md:651` (also :817, :999)
- Quote: "twenty years of thrones" / "nine years of one level — the reign's arithmetic"
- Wrong: the reign length is given two ways and no ledger records an accession date. Twenty years of thrones at age 35 also sits badly with canon decision 1's soldiering years before the crown. Related: :999 cites the Section 9 "Locked arithmetic", which is the future Phase 1 climb, as evidence for nine past years. Author to say.

### LH05-F09 | Minor | category 7 | STRUCTURAL: no
- `ledger-character-hero/_index.md:31-32` (also :188-189)
- Quote: "varys.md | Active | 2026-12-11" (file header reads 2026-12-12)
- Wrong: both files' index rows carry an older Last Updated date than the files. LH01 owns the index; merge if already reported.

### LH05-F10 | Info | category 7 | STRUCTURAL: no
- `varys.md:762`
- Quote: "six relational entries: Valia, Varya, Aegon, Aeries, Grand Marshal Kade, plus two `[N-A]` reservations"
- Observation: five are named, not six.

## FOR ANOTHER INSTANCE
- `aalia.md` and `aeries.md` Section 9 setups blocks also lack Part 30 Row 13 (same root as LH05-F04).

## Totals
Critical 0, Major 2, Minor 7, Info 1. Nothing in the file group unread.

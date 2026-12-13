# /run-canon-audit (second run) 2026-12-13: instance LS02 log

- Instance: LS02
- Lane: ALCA Mode B, ledger-facing (section D of the base protocol)
- Category: 7 (Ledgers and specs)
- Date: 2026-12-13
- Template: 2.1 Side Character (`skills/ledger-schema-law/SKILL.md`); Sections 11/12 shaped by Part 39 Area 41
- File group (each read in full), under `E:\Code\saga-repo\.claude\story-memory\ledger-character-side\`:
  - `bastion-crowe.md`
  - `bramwell-cog.md`
- Index owner: LS01 owns `ledger-character-side/_index.md`; this instance Greps it for its two rows.
- Mode: read-only. The only file written is this log.

## Progress and findings

Preparatory reads: guardrails `_index.md`, canon-scorecard, ALCA, ledger-schema-law, ledger-update-law,
prohibited-creative-acts; `commands/clean-slate.md`; base protocol; Part 37 lines 114-393.

READ IN FULL: `ledger-character-side\bastion-crowe.md` (982 lines)
READ IN FULL: `ledger-character-side\bramwell-cog.md` (1013 lines)

### Findings

- **LS02-F01** | Minor | cat 7 | `ledger-character-side\bastion-crowe.md:20` (also at :425) | "He walks heavily, his boots striking the boards as if the floor might give" against `B39-L01-GAIT-99` "brisk, springing, irregular". Two different walks for one man; a drafter cannot use both as written. | STRUCTURAL: no
- **LS02-F02** | Minor | cat 7 | `bastion-crowe.md:785` | "no prose exists yet (Sweep status in `_index.md`)". `ledger-character-side\_index.md` holds no "Sweep status" note (Grep: only an unrelated "sweeps" at :170). Pointer to a note that no longer exists. | STRUCTURAL: no
- **LS02-F03** | Minor | cat 7 | `bramwell-cog.md:57` (also at :148) | ":57 menu items 7 and 9 ... the author ruled neither" but element 7 (:150) is "REGISTERED BY AUTHOR RULING"; :148 lists "element 5's pending status" but element 5 (:137-138) is ruled at zero. Pre-ruling wording left in place. | STRUCTURAL: no
- **LS02-F04** | Minor | cat 7 | `bramwell-cog.md:700` (also at :19) | `L25-GUARD-99` "a big man's instinct" states a build; Section 1 says "face, hair, build, height and exact age are not given (OPEN-AREA)". | STRUCTURAL: no
- **LS02-F05** | Minor | cat 7 | `bramwell-cog.md:534` | "he can lie about feelings badly and about work not at all —" then the tag: the clause after the dash is missing (cut sentence). | STRUCTURAL: no
- **LS02-F06** | Minor | cat 7 | `bastion-crowe.md:332` (also at :294-295; `bramwell-cog.md:285-287, 329`) | Both files open the ceremonial style at "a formal court opening or a petition"; `azure-sky-kingdom-state.md` A16.3.4 (:540-542, author 2026-10-06) says the full style "is not spoken at a petition". Root text is in the Kingdom-State ledger (its A16.3.2 gate still says petition) and 10 other side files repeat it: charge once. Held at Minor because MODERATE speakers say element 1 only and it is open whether "full style" covers that. | STRUCTURAL: no
- **LS02-F07** | Info | cat 7 | `bramwell-cog.md:407-408` | Stated facts (First Grip cord widths, Brightwater Wash, the hoist catch), under "Open Questions / Scene-Seeds", each end "OPEN-AREA" although no question is named. | STRUCTURAL: no
- **LS02-F08** | Info | cat 7 | `bastion-crowe.md:24` | "(§4 of the file header; §9; author instruction)": the header has no §4 (Section 4 is Ideology). | STRUCTURAL: no

### Checks that passed

- AL-4: all fourteen sections present in both files, in order; Section 11 blocks 11.1 to 11.7 present; tables whole. No Deferred table in Crowe is lawful (created by the first deferral; clean-slate empties it). Section 10, 12, 14 empty to headers; Section 13 at story start (`Debts and limits: OPEN-AREA` is a lawful backfill token).
- Part 39 tallies: both files 291 dimensions, 36 Layers, 13 Signatures; Crowe's 10/244/37 tag split agrees; `_index.md` rows :44, :62, :248, :257 agree (tier, status, file, counts, date 2026-12-13).
- AL-5: kit rows BSC (two sabre manuals) and BRC (none) agree with `character-kits.csv` / `characters.csv`; First Grip and Brightwater Wash have register rows; kingdom open items 1, 3, 5-8, 13-15 exist; Crowe's Chapter 003 cost plan agrees with the spec (:647); Tregear's "Captain" agrees with `azure-sky-military.md:71`.
- AL-6: Grep of both files for the ten forbidden terms: no hit. Residue Grep (Gate, as-built, rollback, WRITTEN, on page, Area block and the rest): only rule and plan text.
- AL-8: Tier B (Crowe) and Tier A (Cog) lawful; realm terms lawful.

### NOT READ

None.

# /run-canon-audit 2026-12-13: instance HA03 log

- Instance: HA03
- Lane: Harness: agents and tooling (section G of the run protocol)
- Category: 6 (Tools and settings)
- Date: 2026-12-13
- Mode: read-only audit. Scripts are read, never run. The only file written is this log.
- File group (each read in full, under `E:\Code\saga-repo\.claude\tools\`):
  - `manual_ledger_query.py`
  - `reset_story.py`
- Checks: (1) `tools/` `.py` files are exactly those `guardrail-authorized-scripts-only.md` names; (2) `manual_ledger_query.py` read-only and `validate` checks match `ledger-manuals/_index.md` and Part 42; (3) `reset_story.py` calls, flags and modes against the reset commands; deletes and rewrites against their promises; dry run and confirmation; hard-coded paths.

## Progress

READ IN FULL: .claude/tools/reset_story.py (779 lines)
READ IN FULL: .claude/tools/manual_ledger_query.py (2752 lines)

## Checks passed

- `tools/` holds exactly six `.py` files (area_docx_creator, area_md_creator, chapter_builder, manual_ledger_query, reset_story, saga_image_creator), the six the guardrail names.
- `manual_ledger_query.py` is read-only: no write, delete, rename or subprocess call; `sys.dont_write_bytecode` is set.
- Access matrix, windows, unlock table, count ranges and institution list agree with Part 42 (weapon axis; composition table sampled, and the tool self-checks it).
- `reset_story.py`: every command call uses existing flags (hard-reset none; reset-story and clean-slate `--keep-specs --keep-agent-memory`; reset-ledgers adds `--ledgers-only`). All four confirm through AskUserQuestion with Cancel. Hard-coded paths exist. The specs registry holds only its three tables. Calendar recorded tables sit under "Events Log" headings as the commands say. No Events Log section found holding baseline rows the script would delete (search partial: it hit its time limit).
- Forbidden realm vocabulary: no hit under `.claude/tools/`.

## Findings

### HA03-F01 | Minor | category 6 | STRUCTURAL: no
- File: `.claude/tools/manual_ledger_query.py:2196` (`cmd_usable_cult`, lines 2137 to 2210)
- Evidence: `state = "Usable" if cell in ("S", "P") else "Conditional" if cell == "R" else "Latent"`
- Wrong: on the cultivation axis `usable` never upgrades a Conditional move from a recorded `COND:` kit token (Part 42 Rule 42.3.3.1 step 4), prints no condition code and no admission-standard information (Rule 42.10.9.1, skill line 1007). The weapon side does all three.
- Why Minor: at the Warrior floor only Monarch Elite/Fusion and True God Mythic cells are Conditional, and no kit row carries a COND token today.

### HA03-F02 | Minor | category 7 (ledger data; the tool masks it) | STRUCTURAL: no
- File: `.claude/tools/manual_ledger_query.py:1884`
- Evidence: `ok_unlock = {UNLOCK_REALM[mt], max(UNLOCK_REALM[mt], CFLOOR, key=realm_pos)}  # table value, or lifted`
- Wrong: C-28 accepts two `unlock_realm` values. Part 42 Rule 42.16.1.3 says the values are those of Rule 42.3.3.2 "unchanged" (design record line 126 too), and Rule 42.10.5.1 wants the exact string. The stock is split: `cultivation/moves/basic/CEL.csv:2` reads `T1 Unawakened`, `BAL.csv:2` reads `Warrior L1 Low`. Basic files: 1,357 rows in 29 files with the table value, 1,575 rows in 36 files with the lifted value, so `validate` passes a mixed ledger.
- Why Minor (not Major schema drift): the Warrior floor is applied separately by `usable`, so no move state changes.

### HA03-F03 | Minor | category 6 | STRUCTURAL: no
- File: `.claude/tools/manual_ledger_query.py:2331` (`kit_rows`, used by `cmd_kit`)
- Evidence: `t = read_table(root, "character-kits.csv")`
- Wrong: `kit CHARACTER` reads only the weapon kit file and omits every row of `cultivation/kits.csv` (Valia, Hercules and Bison hold rows there). Rule 42.10.9.1 says it returns "the kit rows of a character", and Rule 42.10.9.3 has the Pre-Write check read `kit`. The `--axis` option is accepted on `kit` and ignored. The rows do show in `usable`.

### HA03-F04 | Minor | category 6 | STRUCTURAL: no
- File: `.claude/tools/reset_story.py:139`
- Evidence: `AREA_REF = (r'(?<!\d)(?:(?<!Spec )(?<!Spec  )\d+\.\d+\.\d+\.\d{3}(?:\.\d{1,2})?'`
- Wrong: only a reference directly after the word "Spec " is read as a plan reference. Ledgers carry many plan references in other wordings: "Due by: Chapter 1.1.1.003" (`ledger-character-villain/_index.md:67`), "before Chapter 1.1.1.009" (`ledger-character-side/corin-vale.md:19`), "Chapter Specs 1.1.1.001 and 1.1.1.003" (`ledger-named-items/_index.md:128`), "(Ref: 1.1.1.009)" after a spec title (`gunnar-stavik.md:9`). On today's unwritten story a reset (`/reset-ledgers` and `/clean-slate` included) would flag them as written-text references, strip the "(Ref: ...)" ones, and hand the rest to the resolve pass; `/hard-reset` step 4 expects a count of zero. About 40 or more such lines.
- Why Minor: flagged lines are left untouched by the script.

### HA03-F05 | Minor | category 6 | STRUCTURAL: no
- File: `.claude/tools/manual_ledger_query.py:1559`
- Evidence: `for r in kt.rows:` (cultivation kits block, lines 1557 to 1580)
- Wrong: cultivation kit rows are not checked for `kingdom_manual_id` existence or agreement, source channel code, the Varya/Aegon ban or the Tier C/D `ASKED` rule, which C-20 applies on the weapon axis. The guardrail says the validator checks "pointer integrity". A broken cultivation kingdom pointer passes `validate`. Rule 42.16.7.1 does not name these clauses, hence Minor.

### HA03-F06 | Info | category 6 | STRUCTURAL: no
- `manual_ledger_query.py:15` docstring says weapon checks "C-1 to C-22" (C-22 is not run; the rule says C-1 to C-21); line 2237 error text omits the `BR-` prefix that the tool accepts.
- `manual_ledger_query.py:2176`: affinity matching is by substring, so a ledger affinity "Lightning" would also open the Light discipline. No character holds it today.
- Line 1330 names two unimplemented clauses; Rule 42.10.9.1 lists more and says so, which is consistent with the law.

## For another instance

- HC lane: `commands/reset-ledgers.md:39` sends every flagged line to the resolve pass without the "a reference to a spec as a plan stays" exemption that reset-story.md and hard-reset.md carry, although specs are kept.

## Not read

None of the file group.

## Counts

Critical 0 · Major 0 · Minor 5 · Info 1

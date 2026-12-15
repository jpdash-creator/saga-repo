# ledger-manuals — Ledger Index (Part 42 Manual Ledger)

**Ledger Domain:** Cultivation and Weapon Style: Manuals, the Named Moves they carry, the weapon types they teach, and who holds them
**Governed By:** Part 42 (Manual and Weapon Style Law, `skills/manual-and-weapon-style-law/SKILL.md`), Part 6 (Move Taxonomy Law, Areas 2 to 7 and 9), Part 33 (Weapon Law), Part 37 (Ledger Schema Law), `guardrails/ledger/guardrail-ledger-update-law.md`, `guardrails/tools/guardrail-authorized-scripts-only.md` (script 5 reads this ledger)
**Last Updated:** 2026-12-12
**Index Version:** 1.0 (design record; both axes built)

> **Purpose.** One database-style ledger of every manual and every manual-borne Named Move, queried by ID and not by searching text. The author's directive of 2026-10-05: manuals graded Basic to Mythic; every weapon type in the weapon list; Azorion and Gale stocks; personal manuals in a personal file per person; every hero and every Tier A and Tier B side character linked by ID; "instead of using AI for grepping too much we will use IDs, like a database query."
>
> **Where this file stands.** Part 42 owns the rules. This file is the working design record and the folder map. Where it and Part 42 differ, Part 42 stands and the difference is a finding at the next ALCA pass.

## Author rulings recorded here (2026-10-05)

1. **Known but Latent.** Part 6 Area 4.1 (Access Table) is not amended. A character may hold a manual of any grade. Each move in it is **Usable** for that character (the effective realm allows that move type) or **Latent** (learned in form and theory, not executable yet). The manual is a growth track.
2. **School Signature versus Personal Signature.** Signature, Fusion, Catastrophic and Mythic type moves inside an institutional manual are School Moves (Part 6 Area 7.2), owned by the school and teachable. A hero's personal Signature stays identity-bound (Part 6 Rule 9.1, scope amended, purpose kept).
3. **Aalia learned from the Gale academies,** not the Azorion library.
4. **Full depth.** Every manual is named and every manual has its full move roster, in the ledger. Kingdom IDs point at generic IDs. Personal manuals live in one personal file pair per individual.
5. **Seal.** Hercules and Bison are under the Olympus Suppression Seal. Signature and Catastrophic are blocked by the seal. Elite is also Latent (the effective realm gives it no access). Basic, Intermediate and Advanced stay Usable.
6. **Olympus manuals** are personal files with origin Olympus. The origin stays in ledger fields only (Olympus rule in the Hercules and Bison ledgers).
7. **Hero weapon types** are picked by the drafter and marked DERIVED for the author to override.
8. **Tier A and Tier B** side characters get concrete manual IDs (DERIVED, flagged). **Tier C and Tier D** get the eligibility rule only (`eligibility-rules.md`).
9. **One read-only tool,** `.claude/tools/manual_ledger_query.py` (script 5), looks up and validates by ID. It never writes.
10. **Gale firearms reduced** (author, 2026-10-05; Gale is Tier 2 and issues no firearms, Part 33 Area 3.3). For the six firearm types PST MUS RIF SHG CAN GRN: Gale has Common Basic and Common Intermediate manuals only. There are no Gale-origin Advanced, Elite or Signature manuals, and no Gale kingdom row for Common Advanced; Gale NNN numbers are simply not used there. Azorion keeps its full stock. `[DERIVED]` reading of "reduce Gale's firearm counts", flagged for the author to adjust.
11. **Housekeeping approved:** `ledger-manuals/` is the 22nd ledger folder (Threshold O-6); the name `found/` and `FND-` IDs are reserved; `reset_story.py` was changed so a reset restores the CSV `first_area` cells (its Step 5b; edit of an authorized script, no new script). The skill folder keeps the name `manual-and-weapon-style-law`. The requirement ladders in Part 42 Area 6 are approved as drafted. Personal file stems are the lowercase character code (`personal/vrs-manuals.csv`).
12. **Brackenhold joins the register (Canon Amendment 2026-10-08).** The author authorized (2026-10-08, in chat) the origin `Brackenhold`, the kingdom ID prefix `BR-`, the file `kingdoms/brackenhold.csv`, and new halberd manuals up to Signature (no Fusion, Catastrophic or Mythic): `MAN-INT-HAL-011`, `MAN-INT-HAL-012`, `MAN-ADV-HAL-014`, `MAN-SIG-HAL-013`, with 30 moves, numbered as extras after Gale. Taken at the recommended defaults: one Signature manual for Brackenhold (the six-Signature pattern is waived), counts taken by the extras rule (`weapons.csv` unchanged), the neutral register, institution cells `OPEN-AUTHOR` until the Redhaft Vanguard is ledgered, and no character or kit row until a character file exists. Elite and Advanced stay latent and unshown for Warriors. Part 42 Rule 42.10.2.6 holds the rule text.
13. **Move-Naming Law (Canon Amendment 2026-10-08).** The author ruled in chat on 2026-10-08 that a move name is tied to the weapon type and to the level and grade of the move and never to the situation in which it is called: one or two words (at most 5 percent of a manual's moves at three words; Catastrophic and Mythic may use three words but are still mostly two), impact rising with the grade, generic and weapon-based up to Mortal Tier 2 Senior level and generic, weapon-anchored, cultivation-anchored or combined from Warrior level upward, a name that fits the move's function, and never a place, a setting, a tactic or an enemy. Part 42 Rule 42.12.2.3 holds the rule text. A read-only survey of 2026-10-08 found 39,990 moves (39,866 generic and 124 personal) with names of: one word, 6; two words, 4,253; three words, 25,529; four words, 8,497; five or more, 1,581 (whitespace count). The stock predates the law and stands until the author orders a rename pass; a replaced name is kept in the `notes` cell of the move's manual row, because the moves files have no `notes` cell. On the weapon axis `validate` reads no name length (check C-13 reads duplicates, empty names and clashes with a manual title or an institution name); on the cultivation axis its check C-30 counts the words of every move name, fails a name of four or more words and caps the three-word share of each (grade, discipline) file (Part 42 Rule 42.16.7.1). No name is grandfathered: by the author's decision of 2026-12-11 the move `PER-VRS-01-01` carries the name `Lustrous Foible`, a name established in this ledger that meets the law, and at the author's order its former name is not kept in any notes cell. The rename pass that this ruling provided for was carried out on 2026-10-08, and a second rename followed on 2026-10-16; their records are in the section Rename record and retired names below.

14. **Cultivation axis (Canon Amendment 2026-10-16).** The author directed (chat, 2026-10-16, point 8) a second axis for cultivation-based manuals and moves beside weapons: 65 disciplines (50 affinities, 11 soul types, Body Path, Qi Path, Heart, Formation), usable from Warrior and above, all eight grades, counts scaled by prominence, columns as the weapon files plus `affinity_id`. Design: `_design-cultivation-axis.md`; law: Part 42 Area 16. Folder `cultivation/`; built (65 disciplines, 2,837 manuals; its folder map, ID scheme and header lines are below); the weapon axis is unchanged.

## Folder map

```
ledger-manuals/
  _index.md                       this design record
  weapons.csv                     the 79 weapon types, their codes and manual counts
  manuals/<grade>/<WPN>.csv       generic manual definitions, one file per grade per weapon
  moves/<grade>/<WPN>.csv         the moves of those manuals, same split
  kingdoms/azorion.csv            Azorion kingdom IDs -> generic manual IDs, institution, channel, access
  kingdoms/gale.csv               Gale kingdom IDs -> generic manual IDs, institution, channel, access
  kingdoms/brackenhold.csv        Brackenhold kingdom IDs -> generic manual IDs (BR- rows; 13 today)
  personal/<char>-manuals.csv     a person's own manuals (mentor, master, archive, found), one pair per individual
  personal/<char>-moves.csv       the moves of those manuals
  characters.csv                  realm snapshot, seal, weapons for every linked character
  character-kits.csv              which manual each linked character holds, from which source
  eligibility-rules.md            the rule for Tier C and Tier D characters
  _design-cultivation-axis.md     the design record of the cultivation axis (Part 42 Area 16)
  cultivation/                    the cultivation axis (Canon Amendment 2026-10-16)
    affinities.csv                the 65 disciplines, their class and manual counts (the weapons.csv analogue)
    manuals/<grade>/<AFF>.csv     cultivation manual definitions, one file per grade per discipline
    moves/<grade>/<AFF>.csv       the moves of those manuals, same split
    kingdoms/azorion.csv          Azorion rows (CAZ-) -> cultivation manual IDs, institution, channel, access
    kingdoms/gale.csv             Gale rows (CGA-) -> cultivation manual IDs, institution, channel, access
    kits.csv                      which cultivation manual (CMAN- or PCM- ID) each linked character holds, from which source
    personal/<char>-manuals.csv   a person's own cultivation manuals (PCM- IDs); no file exists yet
    personal/<char>-moves.csv     the moves of those manuals; no file exists yet
    characters-ext.csv            soul rung, soul types, heart level and healer flag per character; not written yet
    _rename-map/<GRD>-<AFF>.csv   rename record of the cultivation axis (see Rename record and retired names below)
  _rename-map/<GRD>-<WPN>.csv     rename record of the weapon axis, and PER-<CHR>.csv for the personal manuals
  names.json                      the retired-name list
```

`<grade>` is one of `basic, intermediate, advanced, elite, signature, fusion, catastrophic, mythic`. On the weapon axis, Fusion, Catastrophic and Mythic generic folders hold only a header row for now (the author's kingdom stock stops at Signature), and Catastrophic manuals exist today only as personal manuals. The cultivation axis holds generic manuals in all eight grades.

`<WPN>` is the three-letter code in `weapons.csv`. An ID names its own file: `MAN-ADV-STS-005` is in `manuals/advanced/STS.csv`, and its moves `MV-ADV-STS-005-07` are in `moves/advanced/STS.csv`. `<AFF>` is the three-letter discipline code in `cultivation/affinities.csv`, and a cultivation ID names its own file the same way: `CMAN-BAS-HEA-001` is in `cultivation/manuals/basic/HEA.csv`, and its moves `CMV-BAS-HEA-001-01` are in `cultivation/moves/basic/HEA.csv`.

## ID scheme

| Thing | ID | Example |
|---|---|---|
| Generic manual | `MAN-{GRD}-{WPN}-{NNN}` | `MAN-ADV-STS-005` |
| Move | `MV-{GRD}-{WPN}-{NNN}-{SS}` (SS = 01.. in manual order) | `MV-ADV-STS-005-07` |
| Azorion manual | `AZ-{GRD}-{WPN}-{NNN}` (same GRD, WPN, NNN as the generic row it points at) | `AZ-ADV-STS-005` |
| Gale manual | `GA-{GRD}-{WPN}-{NNN}` | `GA-ADV-STS-005` |
| Brackenhold manual | `BR-{GRD}-{WPN}-{NNN}` (Canon Amendment 2026-10-08) | `BR-SIG-HAL-013` |
| Personal manual | `PER-{CHR}-{NN}` | `PER-VRS-01` |
| Personal move | `PER-{CHR}-{NN}-{SS}` | `PER-VRS-01-07` |
| Cultivation manual | `CMAN-{GRD}-{AFF}-{NNN}` | `CMAN-BAS-HEA-001` |
| Cultivation move | `CMV-{GRD}-{AFF}-{NNN}-{SS}` | `CMV-BAS-HEA-001-01` |
| Azorion cultivation manual | `CAZ-{GRD}-{AFF}-{NNN}` (same GRD, AFF, NNN as the cultivation manual it points at) | `CAZ-ADV-BAL-001` |
| Gale cultivation manual | `CGA-{GRD}-{AFF}-{NNN}` | `CGA-ADV-BAL-001` |
| Personal cultivation manual and move (no file exists yet) | `PCM-{CHR}-{NN}` and `PCM-{CHR}-{NN}-{SS}` | `PCM-VLA-01`, `PCM-VLA-01-04` |

`{GRD}` = `BAS INT ADV ELI SIG FUS CAT MYT`. Character codes: `VRS` Varys, `VLA` Valia, `AER` Aeries, `AAL` Aalia, `HRC` Hercules, `BSN` Bison, `VRY` Varya, `AEG` Aegon; side characters get a three-letter code in `characters.csv`.

**Numbering of `{NNN}` inside one grade and weapon:** Common first, then Azorion, then Gale, then Brackenhold extras (Canon Amendment 2026-10-08) (halberd today: Intermediate 011 and 012, Advanced 014, Signature 013).
- Basic and Intermediate: all Common, `001` upward.
- Advanced: Common `001` to `adv_common_n`, then the Azorion ones (`adv_kingdom_n` of them), then the Gale ones (`adv_kingdom_n`).
- Elite: Azorion `001` to `elite_n`, Gale `elite_n+1` to `2*elite_n`.
- Signature: Azorion `001` to `006`, Gale `007` to `012`. Inside each kingdom's six: the first four are Mortal Tier 2 manuals (minimum realms rise from Warrior to Ruler Level 1 Mid; none above Ruler Level 1 Mid), the fifth is Xiantian, the sixth is Core.

Kingdom rows: a Common manual has an Azorion row and a Gale row (and may have a Brackenhold row); an Azorion manual has an Azorion row; a Gale manual has a Gale row; a Brackenhold manual has a Brackenhold row. The same holds for the cultivation rows `CAZ-` and `CGA-`, which have no Brackenhold counterpart, and `{NNN}` is numbered in the same order inside one grade and discipline (design record section 4).

## Canonical headers (Part 42 may refine; Part 42 stands on a difference)

- `weapons.csv`: `weapon_id,family,name,description,prominence,basic_n,inter_n,adv_n,adv_common_n,adv_kingdom_n,elite_n,sig_n`
- `manuals/<grade>/<WPN>.csv`: `manual_id,grade,weapon_id,origin,title,realm_band,min_realm,energy_req,cultivation_req,affinity_req,sovereignty_req,move_count,composition,tradition,summary,status,first_area,notes`
- `moves/<grade>/<WPN>.csv`: `move_id,manual_id,seq,name,move_type,function,form,cost_class,unlock_realm,description,status,first_area`
- `kingdoms/*.csv`: `kingdom_id,manual_id,kingdom,institution,channel,access,copy_control,local_note,status`
- `personal/<char>-manuals.csv`: the manuals header with `owner,source` added before `status`
- `personal/<char>-moves.csv`: the moves header
- `characters.csv`: `char_id,name,ledger_file,tier,kingdom,realm,effective_realm,blocked_types,affinity,sovereignty,primary_weapons,snapshot_date`
- `character-kits.csv`: `char_id,manual_id,kingdom_manual_id,source,learned_via,mastery,assign_status,note` (weapon axis: `MAN-`, `PER-` and `FND-` manual IDs only)
- `cultivation/affinities.csv`: `affinity_id,domain,name,description,prominence,basic_n,inter_n,adv_n,adv_common_n,adv_kingdom_n,elite_n,sig_n,fus_n,cat_n,myt_n,req_kind,support_role`
- `cultivation/manuals/<grade>/<AFF>.csv`: the manuals header with `weapon_id` replaced by `affinity_id` in the same position: `manual_id,grade,affinity_id,origin,title,realm_band,min_realm,energy_req,cultivation_req,affinity_req,sovereignty_req,move_count,composition,tradition,summary,status,first_area,notes`
- `cultivation/moves/<grade>/<AFF>.csv`: the moves header with `affinity_id` inserted after `manual_id`: `move_id,manual_id,affinity_id,seq,name,move_type,function,form,cost_class,unlock_realm,description,status,first_area`
- `cultivation/kingdoms/*.csv`: the `kingdoms/*.csv` header
- `cultivation/personal/<char>-manuals.csv` and `-moves.csv` (no file exists yet): the cultivation manuals header with `owner,source` added before `status`, and the cultivation moves header
- `cultivation/kits.csv`: the `character-kits.csv` header (cultivation axis: `CMAN-` and `PCM-` manual IDs only)
- `cultivation/characters-ext.csv` (not written yet): `char_id,soul_rung,soul_types,heart_level,healer`

Values: `origin` is `Common`, `Azorion`, `Gale`, `Brackenhold`, `Personal` or `Olympus`. `realm_band` is `M1 M2 XT CF DV` (Mortal Tier 1, Mortal Tier 2, Xiantian, Core, Divine). `move_type` is `Basic Intermediate Advanced Elite Signature Fusion Catastrophic Mythic`. `status` is `Active Dormant Lost Superseded`. `first_area` reads `Not yet established` until an Area writes the name. `assign_status` is `ASKED` or `DERIVED`. CSV cells hold plain text with no bold or italic marks; prose adds them (manual title italic, move name by grade: Basic and Intermediate italic, Advanced and higher bold-italic).

## Composition and move counts

The composition table (moves per type by grade and manual size N = 5 to 15) is fixed in Part 42. A manual's `composition` cell is written as in that table (`B6 I2`). Move counts by grade for generated manuals: Basic 5 to 8, Intermediate 6 to 10, Advanced 8 to 12, Elite 9 to 13, Signature 10 to 12, Fusion 10 to 14, Catastrophic 13 to 15, Mythic 12 to 15. Moves are listed in manual order, lowest type first.

## Names

- Every move name is unique across the whole ledger (all CSVs, all kingdoms, personal files). A manual title is unique too.
- Common manuals and moves use a neutral register. Azorion manuals and moves use the Azorion register: dual-track, paired, twin-court, hawk and azure, basin and river. Gale manuals and moves use the Gale register: wind-sworn, plateau, oath, bearing, no walls.
- Move names follow the Move-Naming Law of Part 42 Rule 42.12.2.3 (Canon Amendment 2026-10-08): one or two words (three only as the rule allows, never four or more), specific to the weapon type, tied to the level and grade of the move, fitted to its function, and never a place, a setting, a tactic or an enemy. The Part 6 Rule 6.2 patterns (Principle + Action, Natural Force + Form, Scale or Number + Effect, State + Consequence) are illustrations of how a name can be built and set no length. Names in the stock made before 2026-10-08 stand until a rename pass. No name may equal a proper name from a widely known published work. No contemporary-Earth anachronism.
- Do not name any new institution, person, place or relic. Institutions come from the existing ledgers (listed in Part 42); where none exists the cell reads `OPEN-AUTHOR` plus a role word.

## Rename record and retired names

The rename pass that ruling 13 provided for was carried out on 2026-10-08, and moves in the weapon-axis Signature manuals and in the cultivation axis were renamed on 2026-10-16. The three records below hold the names those passes retired. They are kept as the rename record (move id, old name, new name) and as the retired-name list (author, 2026-12-12). Each is read-only: no worker edits it, and the `validate` tool does not read it, on purpose. A manual row that a pass touched carries the pass in its `notes` cell, as `moves renamed <date>, old names in _rename-map`. A manual title that the author renames is recorded the same way: one row in the record file of its grade and weapon type or affinity, with the manual id in the first column and `TITLE` in the `form` column; the old title joins `names.json`; and the manual row's `notes` cell adds `title renamed <date>, old title in _rename-map` (first done on 2026-12-13, author).

- `_rename-map/` holds 401 files: `<GRD>-<WPN>.csv`, one for each grade and weapon type (for example `_rename-map/BAS-SHS.csv`), and `PER-<CHR>.csv` for the personal manuals (`PER-VRS`, `PER-AER`, `PER-BSN`, `PER-HRC`, `PER-HRC-HAL`, `PER-HRC-SAB`). Header `move_id,old_name,new_name,form,naming_level,tier`, one row for each move a pass renamed. One row keeps its name and reads `FROZEN` in the `form` column: `PER-VRS-01-01` in `_rename-map/PER-VRS.csv`, whose old and new name are both `Lustrous Foible`.
- `cultivation/_rename-map/` holds 310 files, `<GRD>-<AFF>.csv` (for example `cultivation/_rename-map/SIG-STR.csv`). 276 of them carry the header above, and 34 carry `move_id,old_name,new_name,function`.
- `names.json` holds the retired stock names and the old titles and names of the renames of 2026-12-13. It does not hold every name the passes retired: about 1,976 old names of the rename records (about 924 on the weapon axis and about 1,052 on the cultivation axis) stand in `_rename-map/` and `cultivation/_rename-map/` only, so `find-name` does not report those as retired. The author left the list as it is (open item; author, 2026-12-13).

These records say what was replaced. The rule for replacing a name stays Part 42 Rule 42.12.2.3(g).

## Generation protocol (workers)

1. Read this file, Part 42 (`SKILL.md`), `weapons.csv`, and the two kingdom ledgers for register and tech tier (`ledger-worlds-kingdom-state/azure-sky-kingdom.md`, `gale-kingdom.md`).
2. Own one weapon (or a short list). Write only your own files: `manuals/<grade>/<WPN>.csv` and `moves/<grade>/<WPN>.csv` for the grades basic, intermediate, advanced, elite, signature, and `.claude/temp/manual-staging/<WPN>-kingdoms.csv` (kingdom rows, headerless, merged later by the orchestrator).
3. Row counts must equal `weapons.csv`. Numbering as above. Composition and move counts as Part 42 fixes them. Every move row must carry the correct `move_type` count for its manual.
4. CSV rules: UTF-8, comma separated, double-quote any cell with a comma, no line breaks inside a cell, header row first. Descriptions are one sentence, 8 to 24 words, naming the physical action and what it does, without invented lore.
5. Do not write to any other path. Do not create scripts. Report only counts and any rule conflict.
6. A worker that writes or replaces a move name (new rows, or a rename pass the author orders) follows Part 42 Rule 42.12.2.3. A replaced name is kept in the `notes` cell of the move's manual row as `renamed <move_id> from "<old name>" <YYYY-MM-DD>`. Run `validate` and a name lookup for every new name before reporting.

## Marker legend

`[ASKED]` the author chose it. `[DERIVED]` the drafter inferred it and the author has not yet reviewed it. `OPEN-AUTHOR` a value only the author can set.

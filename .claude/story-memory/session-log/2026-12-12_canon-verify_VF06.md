# Canon audit fix pass: verification VF06

- Instance: VF06, kind VERIFY. Run 2026-12-13.
- Logs verified: `2026-12-12_run-canon-audit_LS01.md` to `_LS08.md` (115 findings).
- Read-only except this log. Paths below are under `E:\Code\saga-repo\.claude\story-memory\ledger-character-side\`.
- Method: Grep and targeted Read of the current files. "C" rows were seen in the current text.

## Count table

| Status | Critical | Major | Minor | Info | Total |
|---|---|---|---|---|---|
| CLOSED | | | | | 93 |
| BY-RULING | | | | | 14 |
| OPEN | 0 | 0 | 0 | 8 | 8 |
| NEW | 0 | 0 | 1 | 1 | 2 |

CLOSED and BY-RULING total 107; with the 8 OPEN, all 115 findings have a status.

## OPEN

### LS01-F12 (Info), half fixed
`max-pryce.md:61`: "**No Named Move register row is written by this registration;** the rows are made at the Gate 2 of the Area that first writes each move". `ledger-named-moves/_index.md` lines 107, 110, 115, 116 already hold rows for him. `gunnar-stavik.md:63` is corrected.
To close: word it as `gunnar-stavik.md:63` is worded (the Gate 2 adds him as user and writes a row only for a name not yet registered).

### LS02-F10 (Info), half fixed
`bramwell-cog.md:974`: "See ledger-people-society-faction/azure-sky-kingdom-state.md §7.3, §7.6 and ledger-worlds-kingdom-state/azure-sky-kingdom.md §7 for the full governance-structure correction record." Neither file holds a correction record. "Above" is corrected. The same phrase stands at `_index.md:51`.
To close: say "for the governance structure" and drop "correction record".

### LS02-F11 (Info)
`bramwell-cog.md:886-901` uses `L14-DELTA-99`, `L14-TRIGGER-99`, `L14-STABILITY-99`, `L14-WITNESS-99`, `L14-DELTA-01` beside bare `L14-PHYSICAL` and `L14-FORBIDDEN`; 11.1 (`:590-595`) registers the bare tokens. FS02 judged the mixed forms lawful; no ruling says so.
To close: one token form in 11.4a, or an author note that the suffixed forms stand.

### LS04-F11 (Info)
`doran-fell.md:62`: "The lower town, off duty, at his own lodging street" (also :22, :43, :67, :513, :539); `edran-voss.md` names the "old quarter". Neither phrase is in any `ledger-worlds-location` file. FS04 left it (an edit would invent a fact); no ruling or Open note records it.
To close: the author records the districts in the Azorion file, or records that they stay unlisted.

### LS06-F12 (Info)
`maren-cole.md:235` (also `ossian-kade.md:171`): "(any Tier 4 peak domains are named in the Phase 1 technology profile) ... (`ledger-people-society-faction/azure-sky-kingdom-state.md` §2, "Technology Level (Part 8)")". The pointer still names the intermediate file.
To close: cite `ledger-worlds-kingdom-state/azure-sky-kingdom.md` Section 2, as `isolde-farrow.md:197` does.

### LS06-F17 (Info)
`ossian-kade.md:210`: "(KEPT — borderline, office-structure-derived, not prose-derived: prior flagged inference ..." still sits between Section 4 fields. It steers nothing and other lines cite it.
To close: move it into the field it qualifies, or the author accepts the form.

### LS07-F12 (Info), half fixed
`tamsin-holt.md:327`: "This block was registered earlier the same day with that slot open", with no anchor date. The header field and the dates are fixed.
To close: replace "earlier the same day" with the registration date, if the author has it.

### LS07-F14 (Info)
`tamsin-holt.md:789` (11.2 Origin cells): "**L34-CLASS** institutional culture ... **L34-END** none pre-registered", words with no catalog codes (no `L34-CLASS-nn` in the file); Part 39 Area 41.1 expects a code per field.
To close: add the codes (an author or checker choice), or record that words are accepted.

## NEW

### VF06-N1 (Minor): stale verbatim quote made by the LS08-F10 fix
`kellan-rothe.md:489` quotes Yun's line as "... quietly growing them, unannounced (§7 — her second unnamed) `[DERIVED]`". The owner line `yun-ashvale.md:757` now reads "(her second is Elder Kellan Rothe, named by the author; §11.4a row 4)". The quote was verbatim before the fix (LS05).
To close: update the quote, or mark it as the wording at the time of the author lock.

### VF06-N2 (Info): pre-amendment rule wording in three Section 14 entries
`max-pryce.md:483`, `magnus-dalsen.md:497`, `corin-vale.md:979`: "(a Tier B change would otherwise be the checker's ...)". Under D6 as now written, Tier B is the author's. The entries are append-only; `post-apply-sync.md` items 15 and 18 list this as an author question, and no note in the files records it.
To close: the author rules to leave them (historical reason), or orders a correction.

## Seen outside the finding list (not counted)

- The clause "any Tier 4 peak domains are named in the Phase 1 technology profile" (the milder form of LS05-F04, fixed at both places LS05 cited) still stands in bastion-crowe:198, bramwell-cog:190, corin-vale:216, maren-cole:235, ossian-kade:171, selene-marrow:200, yun-ashvale:177.
- `ledger-people-society-faction/northern-accord-expeditionary-wing.md:85` says "three members bound"; line 235 says four.

## CLOSED and BY-RULING

### LS01
- F01 CLOSED
- F02 CLOSED
- F03 CLOSED
- F04 CLOSED
- F05 CLOSED
- F06 CLOSED
- F07 CLOSED (count reads 24; side and villain indexes still name Check #22 in the parenthesis)
- F08 BY-RULING (D40; FS01-Q1, kept list)
- F09 CLOSED
- F10 CLOSED (D30, stub deleted)
- F11 CLOSED
- F12 OPEN (above)
- F13 CLOSED (D33c)
- F14 CLOSED
- F15 BY-RULING (D40; FS01-Q3; the clause is now at `_tier-d.md:120`)

### LS02
- F01 CLOSED
- F02 CLOSED
- F03 BY-RULING (D40; FS02-Q2)
- F04 CLOSED
- F05 CLOSED (D18)
- F06 CLOSED
- F07 CLOSED
- F08 CLOSED
- F09 CLOSED
- F10 OPEN (above)
- F11 OPEN (above)

### LS03
- F01 CLOSED
- F02 CLOSED
- F03 CLOSED
- F04 BY-RULING (the author's Tier C ruling, `_index.md:73`)
- F05 CLOSED (D19b)
- F06 CLOSED
- F07 CLOSED
- F08 CLOSED
- F09 CLOSED
- F10 CLOSED
- F11 CLOSED
- F12 CLOSED (Ninth recorded; the remaining "unnamed" lines and "counterpart" phrase are kept under D40, FS03-Q1 and Q2)
- F13 CLOSED (D18)
- F14 CLOSED

### LS04
- F01 CLOSED (D94 for the member list)
- F02 CLOSED
- F03 CLOSED
- F04 CLOSED
- F05 CLOSED
- F06 CLOSED
- F07 CLOSED (D18)
- F08 CLOSED
- F09 CLOSED
- F10 BY-RULING (D40; FS04-Q2)
- F11 OPEN (above)

### LS05
- F01 CLOSED
- F02 CLOSED
- F03 CLOSED
- F04 CLOSED
- F05 CLOSED (D18)
- F06 CLOSED
- F07 BY-RULING (D4, prose fact 213; FS05-Q1)
- F08 CLOSED
- F09 BY-RULING (parts a to c closed; the two registration dates are kept under D40, FS05-Q3)
- F10 BY-RULING (D92; `kellan-rothe.md:408` restored for the author's review)
- F11 CLOSED
- F12 CLOSED
- F13 CLOSED
- F14 CLOSED
- F15 CLOSED
- F16 BY-RULING (D40; FS05-Q2)

### LS06
- F01 CLOSED
- F02 CLOSED ("both orders' codes" at `ossian-kade.md:579` is kept, FS06-Q6)
- F03 CLOSED
- F04 CLOSED (D18)
- F05 CLOSED
- F06 CLOSED
- F07 CLOSED
- F08 CLOSED
- F09 CLOSED
- F10 BY-RULING (D40; FS06-Q1)
- F11 CLOSED
- F12 OPEN (above)
- F13 CLOSED
- F14 CLOSED
- F15 BY-RULING (D40; FS06-Q2)
- F16 BY-RULING (D18, dated rulings kept)
- F17 OPEN (above)
- F18 CLOSED

### LS07
- F01 CLOSED
- F02 CLOSED
- F03 CLOSED
- F04 CLOSED
- F05 CLOSED
- F06 CLOSED
- F07 CLOSED
- F08 CLOSED
- F09 CLOSED
- F10 CLOSED
- F11 CLOSED
- F12 OPEN (above)
- F13 CLOSED (D18)
- F14 OPEN (above)

### LS08
- F01 CLOSED
- F02 CLOSED
- F03 CLOSED
- F04 CLOSED
- F05 CLOSED
- F06 CLOSED
- F07 BY-RULING (the author's Tier C ruling, `_index.md:73`)
- F08 CLOSED
- F09 BY-RULING (D40; FS08-Q1)
- F10 CLOSED (see VF06-N1)
- F11 CLOSED
- F12 CLOSED
- F13 CLOSED
- F14 CLOSED
- F15 CLOSED
- F16 CLOSED (D18)

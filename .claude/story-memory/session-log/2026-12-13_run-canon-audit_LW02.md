# /run-canon-audit (second run) 2026-12-13: instance LW02 log

- Instance: LW02
- Lane: ALCA Mode B, ledger-facing (section D of the base protocol)
- Category: 7 (Ledgers and specs)
- Date: 2026-12-13
- Mode: read-only. This is the only file the instance writes.

## File group

- ledger-worlds-location/: the entity files from moon-of-saha.md to windward-range.md, alphabetical (_index.md is LW01's; Grep only for my rows)
- ledger-worlds-kingdom-state/: _index.md + 6 entity files
- ledger-worlds-travel/: _index.md, alder-bridge.md, gullrock.md
- ledger-worlds-distance/_index.md
- ledger-worlds-calendar/_index.md

## Guardrails read

_index.md, guardrail-alca.md, guardrail-ledger-schema-law.md, guardrail-ledger-update-law.md, guardrail-canon-scorecard.md,
guardrail-prohibited-creative-acts.md, commands/clean-slate.md, base protocol.

## Read record and findings

Templates read: Part 37 Areas 1, 2.4, 2.5, 2.11, 3.1, 3.2, 3.11, 4, 5.

### Batch 1 (calendar, distance, travel, kingdom-state)

READ IN FULL: ledger-worlds-calendar/_index.md (240 lines). Month lengths, offsets, weekdays, fixed days, birth years and Planned Windows recomputed: agree.
READ IN FULL: ledger-worlds-distance/_index.md (131). All travel-time arithmetic recomputed: agrees. Total Entries 21 = 21 rows.
READ IN FULL: ledger-worlds-travel/_index.md (134), alder-bridge.md (54), gullrock.md (56)
READ IN FULL: ledger-worlds-kingdom-state/_index.md (44), azure-sky-kingdom.md (165), gale-kingdom.md (151), brackenhold.md (117), cindervast.md (117), ironshore.md (117), saltmere.md (114)
(findings are listed in the Findings section at the foot)

### Batch 2 (ledger-worlds-location, 26 files)

READ IN FULL (all under ledger-worlds-location/, line counts in brackets): moon-of-saha.md (101), nine-suns-continent.md (235), nivalis.md (94), northern-frozen-marches.md (78), northern-ice.md (74), olympus.md (88), peg-room.md (93), saha.md (110), saltmarsh.md (95), sapphire-ascent-academy.md (177), sapphire-ascent-foundation-yard.md (117), sapphire-basin.md (78), seam-road.md (102), signet-court.md (113), skyvein-forest.md (196), sol-star-system.md (174), southern-march.md (79), southern-sea.md (79), stirrup-ford.md (92), stonemill-crossing.md (89), third-kingdom-castle.md (68), twinpost.md (102), western-reach.md (74), whistledeep-mine.md (88), windward-pass.md (91), windward-range.md (103)

Total: 38 of 38 files read in full. NOT READ: none.

## Checks run

AL-6 and clean-slate residue Grep over the group: only rules, plan references and the Part 28 prohibition list (sol-star-system.md:115). All Events Logs and calendar recorded tables are empty. Cross-references verified by targeted Grep (side/villain/monster entries, hero levels, cited section headings, DIST rows, Part 30 setups rows 4/7/9 as Part macro-story lines 837-842). Not every cited section of the group was opened.

## Findings (Critical 0, Major 0, Minor 9, Info 5)

LW02-F01 Minor, cat 7, AL-5. ledger-worlds-location/whistledeep-mine.md:50. "(cross-ref: `ledger-character-side/_index.md`)". Korth, Gant, Wold, Ulm, Mott, Hurn are Tier D rows in `_tier-d.md` (moved 2026-12-12); no row in _index.md. also at ledger-worlds-kingdom-state/gale-kingdom.md:130 (Dagmar Sund, Ranulf Skeld, sentries). Minor because _index.md:186 points onward. STRUCTURAL: no.

LW02-F02 Minor, cat 7, AL-7. ledger-worlds-location/nine-suns-continent.md:44. "the high dual-integration of Azure Sky Kingdom and Gale Kingdom support a strong TS% baseline". ledger-worlds-kingdom-state/gale-kingdom.md:33 says Gale TS 45%, lowest, technology not its paradigm. STRUCTURAL: no.

LW02-F03 Minor, cat 7. ledger-worlds-location/skyvein-forest.md:75. "the placement, history, ruling, culture... axes are open (§5.12)". Placement was ruled 2026-10-18 (lines 24, 83, 163). STRUCTURAL: no.

LW02-F04 Minor, cat 7, AL-4 / scrub damage. ledger-worlds-location/stirrup-ford.md:73. "### 5.3 — Hazards and Dangers to a Visitor" follows §5.1; there is no §5.2. No reference to stirrup-ford §5.2 found. STRUCTURAL: no.

LW02-F05 Minor, cat 7. ledger-worlds-kingdom-state/gale-kingdom.md:105. "inter-clan matters; the Queen (Aalia's counter-sign authority for military matters)": a fragment in the Law Enforcement line that states nothing about law enforcement. STRUCTURAL: no.

LW02-F06 Minor, cat 7. ledger-worlds-calendar/_index.md:39. "`/reset-story`, `/reset-ledgers` and `/hard-reset` empty the recorded tables". `/clean-slate` is omitted; Part 41 (worlds-calendar-law line 414) and Part 37 Area 3.11 name it. STRUCTURAL: no.

LW02-F07 Minor, cat 7, AL-5. ledger-worlds-travel/_index.md:75-76. Rows read Last Updated 2026-12-13; alder-bridge.md:6 and gullrock.md:6 read 2026-12-12, and the index header (line 6) reads 2026-12-12. STRUCTURAL: no.

LW02-F08 Minor, cat 7, AL-5. ledger-worlds-location/_index.md:226 (also 229, 231, 232, 233). Compliance rows say "STUB (... Proportionality Exception)" for southern-march, northern-frozen-marches, southern-sea, western-reach, northern-ice; each file says "Breadth-and-Depth" (e.g. southern-march.md:70). Index is LW01's: one finding only if LW01 also logged it. STRUCTURAL: no.

LW02-F09 Minor, cat 7, AL-4. ledger-worlds-distance/_index.md:53. Registry B header "ID | From | To | CMS Distance | Context | Established In | Last Updated" lacks the Area 2.11 minimum columns (Classification, First Area Appearance, Entity File, Status) though Area 3.2 names a Classification cell for measurements. STRUCTURAL: no.

LW02-I01 Info. nivalis.md:33. Page phrasing "kills anyone who has not passed the ceiling of the mortal realms" can read as sparing Xiantian cultivators, whom line 31 excludes.
LW02-I02 Info. ledger-worlds-travel/_index.md:52-58. The named Seam Road (seam-road.md) is not in the pending named-routes list.
LW02-I03 Info. cindervast.md:9 and ironshore.md:9 say no capability is established; both files then record industrial forges or shipyards.
LW02-I04 Info. peg-room.md:17 keeps a scene-like sentence ("the king's sense for qi meets nothing of the girl") in a classification field.
LW02-I05 Info. twinpost.md:37 merges the template's CS% and TS% lines into one.

## For another instance

ledger-named-items/_index.md:125-132 holds rows for Skyveil, Thornweft, Ironhush and Suppression Seal with no first Area; check against Threshold O-4 (not judged here).

# /run-canon-audit 2026-12-13: instance SK10 log

- **Instance:** SK10
- **Run:** /run-canon-audit (C-10), second run, 2026-12-13
- **Lane:** CCIA and ALCA rule-facing (section A, skill instances)
- **Category:** 1 (Skills)
- **Date:** 2026-12-13
- **Mode:** read-only; this log is the only file written.
- **File group (each SKILL.md read in full, with the Part's rows in `canon-manifest/skill-index.json`):**
  `worlds-location-law` (Part 13), `worlds-distance-law` (Part 14), `worlds-travel-law` (Part 15),
  `worlds-calendar-law` (Part 41, with the arithmetic check).
- **skill-index.json:** about 88,000 lines; rows are checked by targeted reads and Grep (title, anchor,
  line_count, a sample of `related` edges), not by reading every edge. This is not an unread-file finding.
- **Batching note:** the four files were read first and the log written in one pass after them.

## Files

READ IN FULL: `.claude/skills/worlds-location-law/SKILL.md` (1,006 lines)
READ IN FULL: `.claude/skills/worlds-distance-law/SKILL.md` (990 lines)
READ IN FULL: `.claude/skills/worlds-travel-law/SKILL.md` (953 lines)
READ IN FULL: `.claude/skills/worlds-calendar-law/SKILL.md` (485 lines)

## Checks that passed

- Part 41 arithmetic: month lengths and day-of-year columns (total 365), season day counts, month offsets,
  both weekday formulas, all seven worked examples, the yearly weekday and festival tables, the range and
  date-line examples, the eight Section windows (also matched to Part 30's Phase Day starts), quarter-days,
  Varya's and Aegon's Phase Days, the eight birth years. No error.
- Part 15 travel-horizon and speed tables recomputed; only small rounding (I02).
- AL-6: Grep of the four files for the forbidden realm terms: no hit.
- Manifest: the four rows' `part`, `title`, `output_path`, `area_count`; every Area anchor matches a heading
  (74 of 74); `line_count` matches for Parts 13, 14, 15 (by line numbers) and all ten Areas of Part 41.
  `related` edges sampled (Part 13 Area 1, Part 14 Area 1, Part 41 Areas 1 to 4): targets exist.
  `domain-map.json` rows for Parts 13, 14, 15, 41 agree; `dependency-graph.json` edges for them are consistent.
- Cross-Part citations: a spread verified by Grep or targeted read (Parts 2, 3, 5, 7, 8, 10, 11, 12, 18, 22,
  23, 24, 25, 30, 31, 33, 37, 38 and the ledger pointers), about 60 of the cited numbered items; not all the
  cross-Part table citations of Parts 14 and 15.

## Findings

### SK10-F01 | Major | category 1 | STRUCTURAL: yes
`.claude/skills/worlds-distance-law/SKILL.md:462` (table 454 to 465)
Evidence: "| Core Formation | ~100–1,000 km | ~100–500 km |" followed by "| Divine Transformation–Sea Formation |".
The technique projection table (Area 4.3) has no row for Core Assimilation or Core Solidification, two realms
that Area 4.1 lists and that Phase 1 uses (Core Assimilation is the Sol System cap, Part 3). Area 8.1 N14-4
orders authors to check this table. Their technique range cannot be applied without guessing.

### SK10-F02 | Major | category 1 | STRUCTURAL: yes
`.claude/skills/worlds-distance-law/SKILL.md:505`
Evidence: "| Tier 1–4 | Planetary scale | Instant at planetary scale (light-lag under 1 second) |"
Technology Tier 1 (Settlement) and Tier 2 are given planet-wide instant communication. Part 8 Tier 1 has "oral and
early symbolic communication" and reach of "A single Village to a small settlement cluster"
(`technology-scale-law/SKILL.md:523-525`), and Area 5.1 of the same Part gives Tier 1 no technological sensors.
The telegraph arrives at Part 8 Tier 3. Part 24 reads this table as its ITC-4 ceiling (Area 17 row, line 968).

### SK10-F03 | Minor | STRUCTURAL: yes
`.claude/skills/worlds-location-law/SKILL.md:136` against `:396-399`
Evidence: "Divine Sea Realm historical presence and ongoing Divine Liquid formation" (Class 7) against
"High-grade CPM formation rate; first Divine Liquid formation possible in pockets" (S4).
Sacred Grounds S1 to S3 are Class 7, yet first form Divine Liquid at S4. Area 22.1 and Part 11
(`energy-substance-law/SKILL.md:369`, "by definition Divine Liquid formation environments") say Class 7 ground
forms it. Minor rather than Major: it bites only when a scene draws yield from a low-grade ground.

### SK10-F04 | Minor | STRUCTURAL: yes
`.claude/skills/worlds-distance-law/SKILL.md:335`
Evidence: "| Empire (E-1 to E-3) | 30 Mm – full planetary scale |"
Part 13 Area 8.1 (`worlds-location-law/SKILL.md:361`) makes E-1 "Continental". The 30 Mm floor is about three
quarters of a world's circumference and is above the 30 Mm ceiling of a Km-8 World Kingdom (line 333).
Minor rather than Major: no ledger entry carries an E class today.

### SK10-F05 | Minor | STRUCTURAL: yes
`.claude/skills/worlds-distance-law/SKILL.md:343`
Evidence: "About 10,000 km diameter, about 40,000 km circumference"
A sphere 10,000 km across has a circumference of about 31,400 km; 40,000 km goes with 12,742 km (line 125).

### SK10-F06 | Minor | STRUCTURAL: yes
`.claude/skills/worlds-location-law/SKILL.md:676`
Evidence: "Galaxies contain millions of Star Quadrants"
Part 14 makes a Star Quadrant 1,000 to 10,000 light-years across (line 368), forbids overlap (line 578) and
makes a galaxy 50,000 to 150,000 across. Millions of quadrants cannot fit.

### SK10-F07 | Minor | STRUCTURAL: yes
`.claude/skills/worlds-distance-law/SKILL.md:482`
Evidence: "| Tier 1 (Settlement) | Touch / visual only | ~50 m horizon (flat terrain) |"
Area 9.4 (line 713) gives bare-eye vision "~50 m (close detail) to ~20 km (large features, mountains)".
also at: line 712-713.

### SK10-F08 | Minor | STRUCTURAL: yes
`.claude/skills/worlds-distance-law/SKILL.md:404`
Evidence: "~0.001–0.01 AU (several hundred thousand km)"
0.001 to 0.01 AU is 150,000 to 1,500,000 km; the two figures of the Divine Sea passive range disagree.

### SK10-F09 | Minor | STRUCTURAL: yes
`.claude/skills/worlds-distance-law/SKILL.md:774` (with 385-404 and 462)
Evidence: "can perceive up to 300 km through soul sense but can only directly project a technique to a maximum of ~1,000 km"
Rule P14-P3-1 (line 777) requires detection before any direct technique, so the range beyond 300 km cannot be
used, and "can only" reads as if 1,000 km were the smaller figure.

### SK10-F10 | Minor | STRUCTURAL: yes
`.claude/skills/worlds-distance-law/SKILL.md:968`
Evidence: "communication lag categories ... are calibrated against CMS distance scale: L1 Real-Time applies within local infrastructure reach"
Part 24 Area 10 (`society-information-and-secrecy-law/SKILL.md:496-502`) sets L1 to L4 by channel, not by
distance: L1 includes FTL communication at any distance; L2 includes in-system communication; L3 and L4 are
interstellar. The Part 14 row puts L3 at world scale.

### SK10-F11 | Minor | STRUCTURAL: yes
`.claude/skills/worlds-travel-law/SKILL.md:935`
Evidence: "ITC-3 Courier transmission channels (Part 24 Area 3.3)" and "(Part 24 Area 3.2 ITC-2 subtype CGMP)"
Part 24 Area 3.2 is ITC-1, 3.3 is ITC-2 and 3.4 is ITC-3 (lines 109, 121, 131). The same row gives "Core
Solidification courier = ~0.33c" (that is burst speed; sustained is ~0.1c, line 258) and sends spatial fold
speed to Area 14 (technology FTL; folds are Area 6.3). Minor rather than Major: the channel ids name the target.

### SK10-F12 | Minor | STRUCTURAL: yes
`.claude/skills/worlds-travel-law/SKILL.md:916`
Evidence: "Part 5's pursuit, interception, and travel-phase engagement rules (Part 5, Area 9)"
Part 5 Area 9 is Battlefield Spatial and Cosmological Constraints; pursuit is Area 14.4 Pursuit Rules.

### SK10-F13 | Minor | STRUCTURAL: yes
`.claude/skills/worlds-travel-law/SKILL.md:365`
Evidence: "Governed by vacuum survival rules in Areas 4.2 and 5.3."
Area 5.3 is Core Realm travel economics and holds no vacuum rule; the rules are in Areas 2.2, 4.3 and 5.2.

### SK10-F14 | Minor | STRUCTURAL: yes
`.claude/skills/worlds-calendar-law/SKILL.md:416`
Evidence: "or is revised by `/revise-area`, the continuity-checker ledger pass rolls back the calendar rows"
Rule 41.9.5.2 speaks only of Areas and omits `/revise-chapter` and the date-segment rows of a whole-built
Chapter, which Rules 41.6.2.4 and 41.9.2.3 cover. `commands/revise-chapter.md:139` does recompute them.

### SK10-F15 | Minor | STRUCTURAL: yes
`.claude/skills/worlds-location-law/SKILL.md:433` (with 252-307)
Evidence: "Ambient energy sits at Class 5 (Saturated). The backbone of regional cultivation economies"
No Village, Town or City class takes an Active Formation Zone or sits on one: the tables hold Passive (Class
3 to 4) and Vortex (Class 5 to 6) only, and the World and cosmic tables likewise.

### SK10-F16 | Minor | STRUCTURAL: yes
`.claude/skills/worlds-location-law/SKILL.md:390`
Evidence: "destroyed or degraded by a CSS-7+ consequence event ... is a narrative event of enormous weight (CSS-8+)"
The same Rule 9.1.4 gives destruction two thresholds.

### SK10-F17 | Minor | STRUCTURAL: yes
`.claude/skills/worlds-location-law/SKILL.md:11`
Evidence: "**Governing Canon Parts Cross-Reference:** Parts 3, 4, 5, 7, 8, 10, ..."
The list omits Parts 37 and 40, which the body cites (line 576). also at: `worlds-travel-law/SKILL.md:11`
omits Part 11, cited in Areas 13.2 and 17.1.

### SK10-I01 | Info
`worlds-distance-law/SKILL.md:189`: the CMS Tier 10 example has a galaxy crossing of "more than a year even at
their best FTL rating"; Part 15 Area 12.1 gives Tier 11 lanes 2 to 8 weeks and gates hours. The civilization's
tier is not named, so it is not a contradiction.

### SK10-I02 | Info
`worlds-travel-law/SKILL.md:551-552`: "1–3 weeks" for 4 ly at 50 to 200 times light is 1 to 4 weeks; "2–10
weeks" for 50 ly at 200 to 1,000 times light is up to 13 weeks.

### SK10-I03 | Info
`worlds-travel-law/SKILL.md:858` defers "Dimensional transit (movement between dimensional layers of reality)",
while Part 13 Area 13 lets cultivators enter Resonance Planes (Part 8 Type 9 Level 19 supports the deferral for
technology). Whether plane entry is "transit" is not stated.

## NOT READ

None of the file group.

## FOR ANOTHER INSTANCE

- Part 3 Area 14.6 (`cultivation-power-and-lifespan-law/SKILL.md:1864`): room-sized "Tier 2 (Xiantian Grade)"
  cultivation chambers, while Part 14 Area 6.1 gives Tier 2 a 1 to 5 km radius and puts chambers at Tier 1.
- `canon-manifest/dependency-graph.json`: edges with `authority_part: 1`; no Part 1 skill exists (CM01 to judge).

## Counts

Critical 0 · Major 2 · Minor 15 · Info 3

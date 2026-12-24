# Gate 1 Read-Only Evidence Report — Starward Saga Chapter 004

**Lane:** Read-only Gate 1 evidence lane (Checks #1 / #2 whole-file read certification + targeted continuity audit)
**Repository:** `jpdash-creator/saga-repo`
**Checked-out / `origin/main` commit:** `08258bb` *(note: prompt cited `origin/main cc9164a`; `git fetch origin main` confirmed `origin/main` is `08258bb` and all three files were read directly from this checkout with no writes, commits, or PRs)*
**Chapter audited:** `chapter-004-gate1-fix.md` (575 lines; attached)

---

## 1. Whole-File Read Certification (Unclipped, Chunks <= 120 Lines)

| File | Status | Total Lines | Git Blob Hash | Exact Chunk Ranges Read |
|---|---|---:|---|---|
| `.claude/story-memory/ledger-character-side/kellan-rothe.md` | **COMPLETE** | 1114 | `b3df4cc416f7ef3b38bdd7c2ebdad86a22a1c007` | `1-80`, `81-160`, `161-240`, `241-320`, `321-400`, `401-480`, `481-560`, `561-640`, `641-720`, `721-800`, `801-880`, `881-943`, `944-963`, `961-1016`, `1017-1041`, `1041-1114` *(plus full unclipped read of single long line 33)* |
| `.claude/story-memory/ledger-character-side/max-pryce.md` | **COMPLETE** | 495 | `3ebde7de87a0b7123b456cdd1e8a12b8d3e4c499` | `1-120`, `121-240`, `241-316`, `317-361`, `361-480`, `481-495` *(plus full unclipped tail of single long line 486)* |
| `.claude/story-memory/ledger-people-society-faction/nine-halls.md` | **COMPLETE** | 310 | `0ecf4533e2c406508b4f68e61b2dccfaf9568adb` | `1-91`, `92-121`, `121-203`, `204-243`, `241-307`, `308-310` |

**Chapter text read:** `chapter-004-gate1-fix.md` — **COMPLETE** (`1-120`, `121-240`, `241-360`, `361-480`, `481-575`; 575/575 lines).

---

## 2. Continuity Audit Against `chapter-004-gate1-fix.md`

### A. `.claude/story-memory/ledger-character-side/kellan-rothe.md` — **0 conflicts**
- **Appearance:** Area 02, line 107 only.
- **Title & Address:** Named in narration as `Head Elder Kellan Rothe` (line 107), matching §1 (`Head Elder of the Nine Halls`, Author ruling 2026-10-17). Neither barred form (`Master Rothe`, `Grandmaster Rothe`) appears. He has no dialogue in Chapter 004.
- **Behaviour:** Keeps the same pace as his morning round (`B39-L23-ROUTINE-01`, `B39-L01-GAIT-99`); the yard does not stop for him and two older pupils make room and go back to arguing (`B39-L15-ROOM-99`, `B39-L01-ENTRY-99`). Exercises no cultivation authority.
- **Level / Affinity / Kit:** Stated as `***Ruler Level 1 High***` (line 107), exact match to §2. No unset affinity, soul talent, or manual kit is invented or implied.

### B. `.claude/story-memory/ledger-character-side/max-pryce.md` — **0 conflicts**
- **Appearances:** Mentioned at line 139; at the rail in Areas 03–04 (lines 229–231, 249–253, 267, 329, 349–351, 389); 1v5 bout in Area 05 (lines 393–497); aftermath in Area 06 (lines 503, 509–515).
- **Voice & Prosody:** Matches `PSM-1` (loose, friendly, free contractions, clips when winded) and `PSM-7` (sword-work words in bout exchanges, plain speech socially). Zero em dashes in his speech or thought.
- **Address:** Addresses all pupils by name (Bennet, line 329; Almet, line 419; Hedran, line 427; Ostrel, lines 435, 473; Jorven, line 441; Audren, line 451). Addresses Yun Ashvale as `Grandmaster` (line 493), which is the registered institutional title (`nine-halls.md` §6.1b; `kellan-rothe.md` §7) and matches his registered `B39-L28-AMBIG-04` build-plan note (§11.4a).
- **Level & Affinity:** Identified in speech as `***Senior Level 3 High***` (line 417) with no gap computation (exact match to §2). Harmony-level Swords affinity reach stays unspent (`B39-L36-COST-04`, `B39-L25-ESCAL-05`).
- **Kit & Moves:** Wooden practice sword (`STS`); executes *Coasting Feint* (line 417), *Leaf Pace* and *Binding Riposte* (line 425), and *Quillon Barrier* (line 479) — all italicized only, all in his registered `MAN-INT-STS-003` + `MAN-BAS-STS-007` kit, with *Quillon Barrier* shown only alongside Basic-type moves of its own manual and a step move (§3).
- **Rail Conduct & Behaviour:** Leans on post/blade (`B39-L29-WAIT-05`, lines 229, 483), hand on weapon without drawing (`B39-L01-HANDS-04`, lines 229, 249, 349, 389), watches and comments (`B39-L29-WATCH-02`), attention caught by the rack when Kerra's bout turns and by a nick in his blade when the five are named (`B39-L30-ANCHOR-02`, lines 267, 503), enters certain of winning (`B39-L30-ANCHOR-06`, line 389), praises specifically (`B39-L10-PRAISE-02`, lines 419, 489), accelerates then visibly slows (`B39-L25-TEMPO-07`, `B39-L25-BUDGET-10`, lines 447, 471), gets a count wrong while fatigued (`B39-L27-FATIGUE-02`, lines 473–477), declines to strike a disarmed opponent (`B39-L08-LINE-04`, line 479), lets Almet's condescension jab lie (`B39-L08-COST-08` / `B39-L33-MISREAD-99`, lines 481–483), stays at ease with an unsettled draw and asks the Grandmaster to rule (`B39-L28-AMBIG-07`, `B39-L28-AMBIG-04`, lines 491–493), and cannot answer her question in Area 06 (`B39-L36-CONTRA-04`, lines 513–515).

### C. `.claude/story-memory/ledger-people-society-faction/nine-halls.md` — **0 conflicts**
- **Umbrella & Academy:** Sapphire Ascent Academy under the Nine Halls, with the foundation yard as its floor yard (line 113) — matches §1, §4, §6.1a, §6.5 item 13.
- **Judging:** Grandmaster Yun Ashvale, as Headmaster, judges the intake's first practice bouts herself by a raised hand, while on other days instructors or elders rule (lines 107, 183, 211, 241, 271, 303, 321, 337, 359, 413, 485, 495) — matches §1, §6.1a, §6.5 item 3.
- **Collective Behavior Code (amended 2026-10-17):**
  - Loud practice floor with talk, banter, and shouting; no instructor shames any pupil for pace (lines 113, 219, 229, 389, 471).
  - `NOBODY IS FORCED ACROSS` and `"not yet"` said/heard without shame (lines 187, 293–295, 569); youngest watch from the bench for their first year (lines 183, 539–555; matches line 253 of `nine-halls.md`).
  - Foundation doctrine (first winter vs. second winter crack, line 527) matches §6.3 and the Collective Behavior Code.
- **Rung Ladder & Names (§6.1b, §3):** None of the four barred grade words (`trainee`, `junior student`, `senior student`, `graduate`) is used as a vocative; no sect vocabulary appears; none of the thirteen withdrawn working names appears.

---

## 3. Verdict

**PASS — All three required files (`kellan-rothe.md`, `max-pryce.md`, `nine-halls.md`) were read COMPLETE and unclipped in <=120-line chunks, with 0 conflicts found in `chapter-004-gate1-fix.md`.**

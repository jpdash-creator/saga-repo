# Gate 1 Evidence Lane — `valia.md` & `yun-ashvale.md` vs. Chapter 004

**Verdict: PASS — Both required ledger files read COMPLETE (unclipped, 100% line and character coverage); 0 conflicts found in `chapter-004-gate1-fix.md`.**

- **Repository:** `jpdash-creator/saga-repo` (read-only; no writes, commits, or PRs)
- **Commit note:** Checkout `HEAD` and `origin/main` are `08258bb`; both files' git blob hashes at `HEAD` are identical to `cc9164a`.
- **Chapter audited:** `chapter-004-gate1-fix.md` (575 lines; read complete across `1–100`, `101–200`, `201–300`, `301–400`, `401–500`, `501–575`).

---

## 1. Whole-File Read Certification

| File | Git Blob Hash (`HEAD` & `cc9164a`) | Total Lines | Exact Unclipped Ranges Read | Status |
|---|---|---:|---|---|
| `.claude/story-memory/ledger-character-hero/valia.md` | `835381c7bcf113b74ee73ff8363bbd24d34d3f54` | 1,237 | `1–79`, `80–120`, `121–183`, `184–240`, `241–360`, `361–477`, `478–480`, `481–600`, `601–700`, `701–797`, `798–800`, `801–900`, `901–990`, `991–1080`, `1081–1163` (+ full unclipped line `1115` via `sed -n '1115p'`), `1164–1170`, `1171–1237` | **COMPLETE** |
| `.claude/story-memory/ledger-character-side/yun-ashvale.md` | `4c19e5d412ceb048380d4a7a1ccd40e73ed6eac4` | 1,000 | `1–75` (+ full unclipped line `24` via `sed -n '24p'`), `76–90`, `91–141`, `142–180`, `181–270`, `271–347`, `348–360`, `361–440`, `441–520`, `521–600`, `601–680`, `681–760`, `761–840`, `841–919` (+ full unclipped line `869` via `sed -n '869p'`), `920` (`sed -n '920p'`), `921–1000` (+ full unclipped line `944` via `sed -n '944p'`) | **COMPLETE** |

---

## 2. Audit Findings — `valia.md` vs. `chapter-004-gate1-fix.md`

**Conflicts found:** None.

- **Voice (lines 19, 23, 37, 47, 51, 75, 79, 95):** Plain domestic register outside clinical action; no em-dashes; withholds the road detail without supplying a false reason (line 23, `B39-L09-MECH-99`); states the worst-first doctrine aloud in words fitted to the moment (line 51, `B39-L06-DILEM-04`, `B39-L24-AFFIN-99`); takes a history from Berta before acting (line 55) and gives clear post-treatment instructions (line 91).
- **Address (lines 7, 29, 33, 35, 43, 47, 51, 75, 77):**
  - Inbound: *"Healer Prime"* (line 29), *"Madam"* (lines 43, 77), *"Mother"* from Varya (line 33), *"Aunt Valia"* from Aegon (line 35), *"the Queen"* in third-person report (line 7) — all match §7.
  - Outbound: *"Berta"* to Healer Thaxter (line 51), *"Ansel"* to patient Captain Roke at bedside (line 75) — matches §7 author rulings (line 311). No coined heir honorific or mirrored kinship term.
- **Behaviour (lines 11, 13, 19, 55–69, 91–99):** Worn leather case, steady pace, warm hand on Varya's shoulder (§1); quiet, spectacle-free healing (`B39-L24-AFFIN-99`); Quiet Apprenticeship without curriculum or test (`B39-L16-TEACH-99`); does not notice Varya's counting tell (`B39-L02-BLIND-99`); costly unbilled hours shown by the hour-long hold and resting a hand on the rail when rising (line 91, `B39-L36-COST-99`). Immutables (`L13-MASK-99`, `L25-PROTECT-99`) untouched.
- **Level:** Valia's Ruler Level 1 Mid is not re-stated in Chapter 004; no contradiction.
- **Healing moves & training (lines 57, 61):** *Practised Hand* (`CMV-ADV-HEA-006-02`) fails to hold on Roke's grievous wound as his qi runs dry; ***Resolute Mending*** (`CMV-ADV-HEA-001-07`) holds the repair for an hour. Consistent with §3 (line 203), §14 Evolution Entry 9 (line 1233), and the closed author ruling (self-studied L-2 from Academy copies, Novice grade; not reopened).
- **Evolution state:** Consistent with §14 Entries 1–9 (Entry 9's Area Ref updates at Gate 2).

---

## 3. Audit Findings — `yun-ashvale.md` vs. `chapter-004-gate1-fix.md`

**Conflicts found:** None.

- **Voice (lines 365, 495, 505–565):** Unhurried, unshaded readings with no hedging (lines 505, 509, 527); future indicative / no vocabulary of forbidding (`B39-L10-REFUSE-99`, `B39-L08-LINE-99`); single unanswered teaching questions left standing in silence to Max (line 513), the rails (line 531), and Varya (line 561) (`B39-L29-WATCH-99`, `B39-L10-CRIT-99`); names every student she addresses (`B39-L06-MEM-99`, `B39-L10-NAME-99`, and discharges §9 Scene-Seed for the five smallest children at lines 537–555). No em-dashes; not epigrammatic.
  - **Closed author ruling (not reopened):** Contractions (*"you'll"* / *"You'll"*) in the first-year readings at lines 539–555 are friendly hall delivery, with an EVOLVE at Gate 2.
- **Address (lines 107, 363, 493, 505, 509, 519, 539–557):**
  - Inbound: *"Grandmaster"* from Bennet (line 363) and Max (line 493); *"Headmaster"* used in narration only (line 107) — matches §7 author ruling (line 260).
  - Outbound: *"Pupils"* (line 519) and personal/full names for students (lines 505, 509, 539–557).
  - **Verified non-conflict (lines 555, 557):** Yun addresses *"Varya"* and *"Aegon"* by given name on the Academy foundation-yard benches. In `yun-ashvale.md` §7 (line 293), *"Princess Varya"* is scoped to `(the heir, at court)`; on the Academy foundation yard, no royal vocatives are used and `B39-L10-NAME-99` (*"Her habit governs privately"*) applies.
- **Behaviour (lines 107, 115, 183, 211–497, 501–565):** Hands folded, unhurried, yard settles without a hush (§1, `B39-L01-STILL-99`); judges the intake's first practice bouts herself as Headmaster (§1 line 16); holds her qi in and reads the yard with soul sense (line 107); walks back to the rail after planting her question (`B39-L01-EXIT-99`). Full conformance to the amended Nine Halls Collective Behavior Code (`NOBODY IS FORCED ACROSS`, loud floor, explanation shared freely); no sect vocabulary.
- **Level:** Yun's Ruler Level 2 Low is not stated in Chapter 004; no contradiction.
- **Evolution state:** Consistent with §14 Entries 1–2 (2026-12-15 voice traits with range); Gate 2 EVOLVE pending for lines 539–555 contractions per closed author ruling.

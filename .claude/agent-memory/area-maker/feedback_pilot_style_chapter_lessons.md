---
name: pilot-style-chapter-lessons
description: Lessons from drafting Chapter 1.1.2.001 whole to the author-approved pilot style (Directness Rule, 2026-11-01): quiet-Area length, season check, hidden-detail words, double meanings, Tier D children, hero stillness
metadata:
  type: feedback
---

**Quiet Areas land 20 to 40 percent under the floor on a first pass.** A gate wait in a lean POV (Valia at the Gate) and a child's night (Varya, Area 06) came out near 1,380 and 1,000 words against a 1,650 floor. Plan for about +300 words of living detail from the start (a household beat, a sensory pass, a registered act, an exchange of two lines), never restatement. Count after each Area with the marker-window probe (Grep `\S+` -o, head_limit 12 to 60, offset near the expected marker; tokens are 0-based) and keep the running total.

**Season and place check before any weather image.** Sorvelle is summer (the calendar table). Frost, white breath and cut stubble were wrong: use dew, a chill, trodden grass. Check the crop and the light against the month, and check a gate's compass against the sun (carts leaving a north gate do not have the evening sun "behind" them).

**Words that echo a held detail must be grepped out of the whole file, in their innocent senses.** The dream's detail (leaves, tree, undersides) and the red strips are barred, so I removed "leaves" of a gate (use doors), "a green leaf" in soup, "strip of light" under a door, "red" knuckles. Grep `leaf|leaves|tree|dream|root|strip|red` on the final text.

**Double meanings met this run, fixed by giving each word one job per Area:** rank (row of soldiers vs grade: use rows for the lines of men, keep "name, rank and formation" for grade), walk (passage vs verb: use passage for the corridor), turn (rotate vs bend vs time: landing, corner, middle of the night), held (carry vs extend vs support: offered, took), row (poles vs writing), gate (field gate vs the city Gate: capital G), stone (material vs muster stone), still (motionless vs yet), line. Run `\b(rank|walk|turn|held|row|line|stone|still|post)\b` over the final text.

**A speaking child, even one line, is YC-1 or YC-2 and needs three or more `B39-L30-ANCHOR` codes.** List every speaker of a Chapter (the Bellway boy had one line) in the Tier D block. A silent role-person (a clerk) is still given a code in the hand-off so the Gate 2 row can be written.

**A hero's registered stillness bars deliberate gestures.** Aeries may not "move his hand to touch hers" (STILL-01); render the touch as the other person's act or as a settling of the hands that are already put back. Same care for Aeries's speech: no wind, cold, storm, pressure or still-air words in his quoted lines; weather words in his POV narration are fine.

**Habit clauses to cut on the final pass:** "as she walked every place before she went into it", "as he kept everything", "as she took in any room", "and that was enough". Show the act only.

**A caller's PLAN can reorder the spec's anchors** (Gullrock before the river). Follow the plan, and flag the variance in the hand-off so the spec sync at Gate 2 can record it.

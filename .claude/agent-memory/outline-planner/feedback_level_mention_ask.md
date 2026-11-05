---
name: feedback-level-mention-ask
description: Level-once amendment 2026-10-31 - ask the author per named person whether power level is mentioned; record in the level table
metadata:
  type: feedback
---

**Rule (author, 2026-10-31):** once a named person's level has been shown, narration does not pick it up again until the level changes, unless the Chapter Spec says so; repetition was the fault.

**Why:** the author found restated levels repetitive across Areas and Chapters.

**How to apply:** at Chapter Spec creation and revision, for every named character who appears, ask via `AskUserQuestion` (grouped into as few calls as possible, up to four questions each): "Not mentioned (already shown, unchanged)" as the default where already shown, "Mention once (new, changed or revealed)", "Mention in a stated way (fight, ceremony, sensing)". Never-yet-shown persons default to Mention once and only the way is asked. Record in the level table: a Mention column and a "level last shown in" reference (Chapter or Area). Ledger and Engagement Ledger still hold every level. An unanswered person is an open item.

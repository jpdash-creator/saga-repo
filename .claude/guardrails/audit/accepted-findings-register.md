# Guardrail: Accepted Findings Register

**Source:** this guardrail (the audit layer has no skill file) · Author ruling, 2026-12-14
**Applies to:** `/run-canon-audit`, every Continuity Checker lane instance it launches, and any other audit
pass that reads a file listed here

## The rule

An entry below is a finding the author has read and **accepted as it stands**. No audit raises it
again, lists it or scores it, at any severity.

- A finding matches an entry when it is about the same file and the same fault, whatever its line
  number or wording.
- The acceptance covers only what the entry says. A different fault in the same file, or the same
  fault in a file the entry does not name, is raised as usual.
- When the accepted text has since been rewritten so that the entry no longer describes it, the
  auditor raises it again and names the entry ID.
- Only the author adds, changes or removes an entry. A fix is never recorded here: a fixed finding
  simply stops being found.
- An audit summary states how many entries it applied, so nothing is hidden silently.

## Entries

| ID | Date | File or files | What is accepted | Author's reason |
|---|---|---|---|---|
| AF-001 | 2026-12-14 | `skills/character-hero-law/SKILL.md` (Rule 17.2.2.1 and Area 3.1), against Part 16 Rule 16.16.4.2 and Part 3 Areas 7.1, 7.2 and 7.5 | The Hero law states that a hero cannot win across a 3-minor-step gap inside one Realm without a Part 28 variance, while the other Parts give a hero a Combat Level Advantage, a limit break and a Realm-boundary count. Both readings stay. | Author chose to accept both |
| AF-002 | 2026-12-15 | `skills/narration-content-density-law/SKILL.md` (TECHNOLOGY category), against Part 30 and Part 8 | The density law gives Tier 1 through Tier 6 as the technology range Phase 1 reaches, while the story and technology laws set Phase 1 at Tier 3 operational, Tier 4 if events drive it. It stays. | "The story will reach there in future chapters" |

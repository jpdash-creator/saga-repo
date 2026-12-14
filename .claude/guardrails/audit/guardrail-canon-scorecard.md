# Guardrail: Canon Scorecard: Whole-`.claude` Coverage and Audit Scoring

**Source:** this guardrail (the audit layer has no skill file) · Canon v10.0 · added by author request 2026-12-12
**Applies to:** `/run-canon-audit` and the Continuity Checker instances it launches

## The rule

`/run-canon-audit` covers every file under `.claude/` and ends with a scorecard. CCIA, FCIA and ALCA keep their
own dimensions and rules; this guardrail adds only the harness lanes, the coverage inventory and the scoring.

## Coverage inventory

Before launching any lane, the orchestrating command lists every file under `.claude/` and assigns each to
exactly one row below. A file that fits no row is a **Major** finding in the category it sits closest to. Each lane is split across continuity-checker instances by disjoint file groups, as many as it takes for every file of the lane to be read in full: each file goes to exactly one instance, no file goes to two, and a file that no instance read is reported as not read (Canon Amendment 2026-12-12).

| # | Category | Files | Lane | Weight |
|---|---|---|---|---|
| 1 | Skills | `skills/` | CCIA and ALCA rule-facing | 20 |
| 2 | Guardrails | `guardrails/` | CCIA | 15 |
| 3 | Canon manifest and docs | `canon-manifest/`, `docs/` | CCIA (AL-9 from ALCA) | 10 |
| 4 | Commands | `commands/` | Harness: commands | 10 |
| 5 | Agents and agent memory | `agents/`, `agent-memory/`, the calibration result | Harness: agents and tooling | 10 |
| 6 | Tools and settings | `tools/`, `settings*.json`, `temp/`, loose files | Harness: agents and tooling | 5 |
| 7 | Ledgers and specs | `story-memory/` except `calibration/` and `session-log/` (specs are audited, not scored) | ALCA | 15 |
| 8 | Written story | the FCIA scope under `projects/novel-starward-saga/` (outside `.claude/`) | FCIA | 15 |

**Not audited**, and named as such in the report: `tools/__pycache__/`, `*.lock` files,
`story-memory/session-log/` (a log, never canon) and `story-memory/calibration/` passages (test material,
run only by the calibration check).

**The Manual Ledger** (`story-memory/ledger-manuals/`) is too large to read file by file. The orchestrating
command runs `python -X utf8 -B .claude/tools/manual_ledger_query.py validate` (read-only) and hands the output to
the ALCA lane, which reads the folder's `_index.md` files and opens a CSV only to confirm a reported problem.
The report says the folder was checked this way.

## The harness lanes

Both lanes are read-only, in every instance that runs them. No instance edits an audited file (each writes only its own session log).

**Commands.** Every `commands/*.md` file is checked for: a path, script, agent, skill or command it names that
does not exist; a step that contradicts a guardrail or a skill; a missing confirmation where
`guardrail-command-law.md` requires one; a command number that is duplicated or disagrees with
`guardrail-command-law.md`; and a destructive step with no preview or cancel.

**Agents and tooling.**
- `agents/`: frontmatter, model and tool list agree with what the body asks the agent to do; no instruction
  contradicts a guardrail.
- `agent-memory/`: each `MEMORY.md` line points at a file that exists and each file is listed; no note
  contradicts current canon or names a file that is gone.
- `tools/`: the scripts are exactly the six of `guardrail-authorized-scripts-only.md`, and each still does what
  that guardrail says it does (read, never run here).
- `settings*.json`: parses; no stale or over-broad permission; no secret. A secret is reported by file and key,
  never quoted. No setting is changed by the audit.
- `temp/` and loose files: leftovers and stray files, reported, never deleted.

## Severity

| Severity | Deduction | Means |
|---|---|---|
| Critical | 25 | Canon or a safeguard is broken: two authorities that cannot both be followed, a Tier 0 breach, an unauthorized script, forbidden realm vocabulary, a route to losing story or ledger data |
| Major | 10 | Work will likely go wrong: a broken reference, a command or agent that disagrees with its guardrail, ledger schema drift, a stale count or status that steers behaviour, a MISSED calibration passage |
| Minor | 3 (at most 30 in one file) | Untidy but harmless to output: stale wording, a docs mismatch that steers nothing, a stray file |
| Info | 0 | An observation |

One root cause is one finding, however many files show it, and it is charged to one category, the one that
owns the rule. Every finding names a file and line and says what is wrong. A finding without evidence is not
scored.

## Scoring

- **Every category is scored per file** (Author ruling, 2026-12-14). Each audited file of the category starts at 100,
  loses the deductions of its own findings, and never goes below 0. The Minor deductions of one file total at most
  30 points; Critical and Major deductions are not capped.
- **Category score** = the average of its files' scores, rounded to a whole number. A finding counts against the file
  its line is in. The report also gives each category's Critical, Major and Minor totals and how many files have no
  Major finding, so the average hides nothing.
- **Specs are left out of the score** (Author ruling, 2026-12-14): nothing under
  `story-memory/phase-section-part-chapter-area-specs/` is counted, as a file or as a finding. They are reviewed
  when the story is written. An audit still lists their findings, under their own heading.
- **N/A**: a category with nothing to check (no written Areas, for one) is marked N/A and left out.
- **PARTIAL**: a lane that could not read all of its files says which. Its categories carry the word PARTIAL,
  and so does the overall score. An unread file is never counted as clean.
- **Overall** = the weighted average of the scored categories (sum of score × weight, divided by the sum of
  the weights used), rounded to a whole number.
- **Critical cap**: with any Critical finding open, the overall is no higher than 69.
- **Bands**: 90 to 100 Healthy · 75 to 89 Sound · 60 to 74 Needs work · below 60 At risk.

The score informs and never governs: it fails no Area, blocks no command and authorizes no fix.

## Accepted findings

`guardrails/audit/accepted-findings-register.md` lists the findings the author has accepted as they
stand. Every lane instance is handed it, and a finding that matches an entry is not raised or scored.
The Summary says how many entries applied (Author ruling, 2026-12-14).

## The report

The Unified Audit Summary prints, in this order: the overall score and band; one table row per category
(score, weight, Critical/Major/Minor counts, files checked); the findings, most severe first; the files not
audited or not read. It is logged to `story-memory/session-log/`.

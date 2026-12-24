# Chapter 004 — Gate 2 scoped recheck

**Verdict: PASS for the requested scoped recheck.** The three record repairs are in place, the Gate 1 date relay and named-result list are now verifiable, both validators exit 0, and the CDL-2 tracker matches its report. This is not a new full Gate 1 clearance: the archive still records independent evidence FAILs for Gate 1 #1 and #2 and contains no consolidated independent PASS for them.

**Chapter:** Starward Saga, *The Measure of a Gift*, `1.1.1.004`. **Ref:** `devin/1798091465-chapter-004`, fetched at `464b789cc4fb2fdc4ca3e54c025956a01e93534a`. **Comparator:** `40f24fd63b64ffff61617680636c7d3dc0634124`. Checks ran in a detached worktree at the pin. No source or generated outputs were written by the audit, and no commits, PRs, or graph refresh were made.

Graph lookups: `1.1.1.004`, `Midrib Stay`, `check20-1`, `gate1-check20-1-opponents`, `gate1-date-relay`, `cdl2`, `chapter-004-cdl2-score-report`, `manual_ledger_query`, `scripts/verify`. Lookup hits were used for routing only.

## Results

| Item | Verdict | Direct evidence |
|---|---|---|
| *Midrib Stay* first appearances | **PASS** | MD L306–308 names and demonstrates the guard. `ledger-manuals/moves/basic/STS.csv:2` sets `MV-BAS-STS-001-01` to Chapter 004 (Ref: `1.1.1.004`), the only changed CSV field. `ledger-named-moves/_index.md:107` sets that same chapter and updates the row date; Kerra’s return pointer is at `ledger-character-side/_index.md:151`. Spec L724 names the demonstration. |
| Move-user pointers | **PASS** | 22 reciprocal links checked by move and ID where the ID is recorded. Kerra and Bennet point back from `ledger-character-side/_index.md:151–152`; Max’s live-use note and existing kit are at `max-pryce.md:62,67`. Hedran, Almet, Ostrel and the two opponents point back from `_tier-d.md:121–123,130–131`; the two collective rotation moves point back from `sapphire-ascent-foundation-yard.md:8`. Register L101–120, prose L222–232, 274, 306–308, 330–336, 364, 424–448, 466 and 488 agree. The five’s individual users are not assigned where the prose at L466 does not identify them. The check is of this Chapter’s reciprocal pointers, not a certification of pre-existing generic users planned elsewhere. |
| Two unnamed Tier D opponents | **PASS** | `_tier-d.md:130–131`: active role-only rows first recorded at `1.1.1.004`; the Code cells match `gate1-check20-1-opponents-report.md:18,24` verbatim. Neither role label invents a personal name or revives a withdrawn one. The report’s two PASS rows (L7–8) cover the heavier Blood-stage pupil facing Kerra and the Senior Level 1 Mid girl facing Bennet. MD L208–210, 280–284, 312–320 and 364–376 support the recorded roles and bout outcomes. |
| Gate 1 confirmed date relay | **PASS** | Relay L7–8 gives manuscript L3 and L105, reproduced at MD L12 and L114. Removing the nine-line builder front matter yielded 575 lines with the same Git blob as the confirmed manuscript named in relay L3 and closeout L13: `fe17228ac7f597b0dfb61c95c3c9070eb4406bb4`. Both italic lines match exactly: *Year 1247, Ilovany, Nuvil, Day 2* and *Year 1247, Ilovany, Orvil, Day 8*. Re-audit L91–92 corroborates them. The original standalone attachment was not needed for the byte-identity check. |
| Gate 1 named-result list | **PASS — recording only** | Session log L15–59 contains #1–#24 in order with the names and dispositions, plus supplemental outcomes. Compared with `gate1-re-audit.md:60–85` and `gate1-closeout.md:3–9`. The re-audit's HOLD is preserved: targeted #18 passed after the seam fix; #1/#2 remained evidence FAILs in the targeted rerun, with scoped supplemental reads and lead-relayed pre-write clearance, but no archived consolidated independent PASS. Neither the list nor this recheck upgrades those outcomes. |
| Manual Ledger validator | **PASS** | Native command; exit 0, `RESULT: 0 FAIL, 1 INFO`. The only advisory is the existing EAR support-share item. |
| Canon graph verifier | **PASS** | Native command; exit 0. No duplicate/dangling nodes or links, archive entries, unrepresented CSV or text lines, or wrong skill-index bounds. |
| CDL-2 tracker | **PASS** | `section-1-aggregate.md:102,108–113,119,130–159,204` matches `chapter-004-cdl2-score-report.md:7–39,48–50`: one whole-Chapter row, six blocks, 10,198 words and 277 narrative paragraphs. Category cells in tracker order: 58%, 31%, 19%, 7%, 40%, 43%, 5%, 24%, 20%, 9%, 4%; content floor met (Combat primary at 58%); move run 0, 22 distinct. Section total 35,908 words in 21 blocks; the below-reference Cultivation Growth figure is advisory. |
| Previously passed items | **PASS — dispositions unchanged** | The literal diff does touch some files that held passed rows. The changes are repairs or administrative/evidence updates, not changes to prior passed content: four index dates updated; Berta and Rafe’s stale descriptors shortened to what MD L14–18, 50–72 and 100 show; destination/return pointers added without changing the earlier move IDs or nine code strings; Spec L724 adds Headmaster and *Midrib Stay*; session log expands the audit trail. The Markdown/DOCX, hero and Yun evolution ledgers, calendar, named-items ledger, Chapter Spec registry, and original nine-code reports are unchanged. Validators’ scripts are unchanged. The complete 56-file inventory follows. |

## Native check output

`python3 -B -X utf8 .claude/tools/manual_ledger_query.py validate`:

~~~
INFO C-29 cultivation/moves/*/EAR.csv: EAR: Support share 9% is below the Secondary target 15%
checks not implemented by the tool: C-22 (registered rows) and the C-10 per-grade default comparison
RESULT: 0 FAIL, 1 INFO
manual validator exit=0
~~~

`python3 -B -X utf8 canon-graph/scripts/verify.py`:

~~~
duplicate node ids 0
dangling links 0
graph entries sourced from project archives 0
csv rows 125749 without their own id node 0
text lines 127037 with no node 0
index start lines wrong 0
index end lines wrong 0
graph verifier exit=0
~~~

`git status --porcelain=v1` returned no output in the recheck worktree after both commands. The non-archive story-memory diff passed `git diff --check`; the wider diff flagged existing Markdown hard-break spaces now tracked in the archived flow and original post-write reports. Those are formatting, not substantive changes to passed content.

## Complete diff inventory

Paths are relative to the repository root. Blob SHA is at `464b789`. Ranges are inclusive, at most 120 lines per chunk. “Inventory only” means file identity/classification, not a full content read; generated graph data was checked by the native verifier. Named archival evidence outside the recheck is not re-audited. The story-memory entries below use direct changed hunks and cited excerpts; they do not certify full unrelated ledger text.

| Path | Change and classification | Blob SHA | Read ranges |
|---|---|---|---|
| `.claude/story-memory/cdl2-density-tracking/phase-1/section-1-aggregate.md` | M — CDL-2 score and weighted Section updates | `e3c09285b8945bc5c6c6792129dfe4ab928ac9a2` | 99–159, 201–204 |
| `.claude/story-memory/ledger-character-side/_index.md` | M — Kerra/Bennet reciprocal pointers | `ad120311eb349355dd2cc7ffa89f70c0f1c258be` | 148–152 |
| `.claude/story-memory/ledger-character-side/_tier-d.md` | M — Two role rows, pointer additions, narrowed ward descriptors; code cells compared | `efe427243b88b61a3b9736ad03e293afc81d08e2` | 56–58, 121–131 (both commits) |
| `.claude/story-memory/ledger-character-side/max-pryce.md` | M — Proposed-use wording → live use and return pointer | `16a81018a138de7fc5ac15b8f06c37cf21dc89ca` | 62–67 |
| `.claude/story-memory/ledger-manuals/moves/basic/STS.csv` | M — Midrib Stay first_area only; CSV compared | `8b36b656560362af8656358d845df7303d9f627b` | 1–3 |
| `.claude/story-memory/ledger-named-moves/_index.md` | M — Midrib Stay appearance plus user destinations | `b4087e95c2b2fc35a0cf7b309661666ed0d22c9d` | 100–120 |
| `.claude/story-memory/ledger-people-society-faction/_index.md` | M — Aster House: Last Updated only | `464a298c767864ca8290ff30e6dd99df4acd502a` | 38 |
| `.claude/story-memory/ledger-worlds-location/_index.md` | M — Hospital, yard, Academy: Last Updated only | `66c0a14a9fa7d00164da6f524b75a09d34a1e9c2` | 94–99 |
| `.claude/story-memory/ledger-worlds-location/sapphire-ascent-foundation-yard.md` | M — Institutional and opponent move-use pointers | `3804e052c059e726d4fbad68143a3c25a88ef23c` | 8 |
| `.claude/story-memory/phase-section-part-chapter-area-specs/phase-1/section-1/part-1/chapter-004-spec.md` | M — As-built named-things line only | `2161bc44616a4b4242cbda545454f82c7d689634` | 724 |
| `.claude/story-memory/session-log/2026-12-24_create-chapter_1.1.1.004.md` | M — Audit trail, date relay, named results and score | `0da30456d4fcc30038e54fd00c16dc1a0686a79f` | 1–65 |
| `.claude/story-memory/verified-reads/ch004/build-notes.md` | A — Archived build, audit or source evidence | `0ab3e658f6077ea3ac90a287263238844405d564` | — (inventory only) |
| `.claude/story-memory/verified-reads/ch004/chapter-004-cdl2-score-report.md` | A — Archived scoring evidence | `33071d3e044e975ff29600d60df06aed29421e3c` | 1–52 |
| `.claude/story-memory/verified-reads/ch004/gate1-check20-1-opponents-report.md` | A — Archived validation of role-only code strings | `7c37ba3442a502202d230a03f1004b505dbd22c0` | 1–48 |
| `.claude/story-memory/verified-reads/ch004/gate1-check21-rulings.md` | A — Archived build, audit or source evidence | `1b80247be860462e41c5e111b8c86256f206920b` | — (inventory only) |
| `.claude/story-memory/verified-reads/ch004/gate1-closeout.md` | A — Archived targeted rerun and its HOLD | `59fe3f98525464529ee836bac23164511426a13f` | 1–34 |
| `.claude/story-memory/verified-reads/ch004/gate1-date-relay.md` | A — Archived exact date relay | `4bfc04002f254a15dd4dfeb9a706befc0d2b60d0` | 1–8 |
| `.claude/story-memory/verified-reads/ch004/gate1-evidence-governing-sources.md` | A — Archived source evidence; HOLD preserved | `1ec30296dc6f4a6ee645b5d3f879dd9ccd333e9a` | 3 |
| `.claude/story-memory/verified-reads/ch004/gate1-evidence-kellan-max-ninehalls.md` | A — Archived supplemental source evidence | `b7c44131bbc458ebe50430b41352cf941ffec9d8` | 49 (verdict heading search) |
| `.claude/story-memory/verified-reads/ch004/gate1-evidence-valia-yun.md` | A — Archived supplemental source evidence | `761b3735e0b1621df7329c273abb37523dae6aa6` | 3 |
| `.claude/story-memory/verified-reads/ch004/gate1-evidence-varya-aegon.md` | A — Archived supplemental source evidence | `652afbf62b37ef4f2d2b96f1c309c9783e68d17a` | 3 |
| `.claude/story-memory/verified-reads/ch004/gate1-flow-review.md` | A — Archived build, audit or source evidence | `266af46c1f657d733b0139bd154dc28196e2ccc8` | — (inventory only) |
| `.claude/story-memory/verified-reads/ch004/gate1-re-audit.md` | A — Archived 24-check results and dates | `41aceaad8fe565565429ee059936c25843e5a916` | 1–12, 60–85, 88–92 |
| `.claude/story-memory/verified-reads/ch004/gate1-report.md` | A — Archived build, audit or source evidence | `cdccfb341d4586abc8ed623dce8451b5ead38c4e` | — (inventory only) |
| `.claude/story-memory/verified-reads/ch004/gate2-post-write-audit.md` | A — Archived build, audit or source evidence | `515b4d31dedc8eb4a3b2bef912d357c8d4f1357f` | — (inventory only) |
| `.claude/story-memory/verified-reads/ch004/reads-people.md` | A — Archived build, audit or source evidence | `59de4ae5164d61999b0b2847c5cefda5ef70b00c` | — (inventory only) |
| `.claude/story-memory/verified-reads/ch004/reads-places-world.md` | A — Archived build, audit or source evidence | `c44d80368b91d7f95005e7a84be907b6b0400950` | — (inventory only) |
| `.claude/story-memory/verified-reads/ch004/reads-story-form.md` | A — Archived build, audit or source evidence | `38c8c04bd4cbbd017cde7a9eafca0fb179293b56` | — (inventory only) |
| `.claude/story-memory/verified-reads/ch004/spec-continuity-recheck.md` | A — Archived build, audit or source evidence | `611906e980871cc1edcf283d9212a87a3ba76971` | — (inventory only) |
| `.claude/story-memory/verified-reads/ch004/spec-continuity-review.md` | A — Archived build, audit or source evidence | `7bc1673f579fec93519e058054c70ef1b7d58c89` | — (inventory only) |
| `.claude/story-memory/verified-reads/ch004/spec-healing-options.md` | A — Archived build, audit or source evidence | `7eda35e0a1b92b9412885e7f1438febafbf1f9f2` | — (inventory only) |
| `.claude/story-memory/verified-reads/ch004/spec-light-audit-close.md` | A — Archived build, audit or source evidence | `62133f078a6426b9aee69727c0abdc59e4be0d09` | — (inventory only) |
| `.claude/story-memory/verified-reads/ch004/spec-light-audit.md` | A — Archived build, audit or source evidence | `6af2a71698b2eca008e77f9a4e4690c2891c091e` | — (inventory only) |
| `.claude/story-memory/verified-reads/ch004/spec-outline-recheck.md` | A — Archived build, audit or source evidence | `62ef8d4213100c6bfeaae0ebe9ab2b9f9b7d08bf` | — (inventory only) |
| `.claude/story-memory/verified-reads/ch004/spec-outline-review.md` | A — Archived build, audit or source evidence | `681054db476cb043b046e08b0a2080e149110680` | — (inventory only) |
| `.claude/story-memory/verified-reads/ch004/step0-outline-review.md` | A — Archived build, audit or source evidence | `1ff4d7830aa1df94290b2f5c44c85774d47ccabb` | — (inventory only) |
| `canon-graph/graph.json` | M — Generated graph/lookup data | `012a6ea64b0f55f658e8acd4341db5d03ebc0b5b` | — (inventory; verifier) |
| `canon-graph/history.tsv` | M — Generated graph/lookup data | `fcbda2bcfff2c00356fd2943e8c9b167804d44fe` | — (inventory; verifier) |
| `canon-graph/lookup/agents.tsv` | M — Generated graph/lookup data | `3253c5b7698c3cb20b14740d8425f8bcda5e219c` | — (inventory; verifier) |
| `canon-graph/lookup/areas.tsv` | M — Generated graph/lookup data | `cafe8c828c343795df8e4b849aaa8203bc844544` | — (inventory; verifier) |
| `canon-graph/lookup/checks.tsv` | M — Generated graph/lookup data | `b7ed707e8625e82d0726bab8c43314cb26e02a7c` | — (inventory; verifier) |
| `canon-graph/lookup/codes.tsv` | M — Generated graph/lookup data | `34695fe42eca438a7d556e4fc1cdbbcb1a58272f` | — (inventory; verifier) |
| `canon-graph/lookup/commands.tsv` | M — Generated graph/lookup data | `e020e1505b1df1e0a652dc7aea964a5a43d95e98` | — (inventory; verifier) |
| `canon-graph/lookup/concepts.tsv` | M — Generated graph/lookup data | `310f6d06c9ddb936582a2259db712da4e5d395f9` | — (inventory; verifier) |
| `canon-graph/lookup/files.tsv` | M — Generated graph/lookup data | `ad94915449ec5d647250d3078332245e3eb9c415` | — (inventory; verifier) |
| `canon-graph/lookup/ids/AZ.tsv` | M — Generated graph/lookup data | `6da753702e3d9d100f1c121e85841e7136815ffb` | — (inventory; verifier) |
| `canon-graph/lookup/ids/CAZ.tsv` | M — Generated graph/lookup data | `2a7d35cede592e411ab7d06eb7d2c801ac0640d9` | — (inventory; verifier) |
| `canon-graph/lookup/ids/CMAN.tsv` | M — Generated graph/lookup data | `d1764456efde98c362a18173fd69afe35932cf37` | — (inventory; verifier) |
| `canon-graph/lookup/ids/CMV.tsv` | M — Generated graph/lookup data | `38c2a3728c12588be3b15defd9124676ca100367` | — (inventory; verifier) |
| `canon-graph/lookup/ids/MAN.tsv` | M — Generated graph/lookup data | `bfd167a8e5e4653fffcc35989dc6d643dc709208` | — (inventory; verifier) |
| `canon-graph/lookup/ids/MV.tsv` | M — Generated graph/lookup data | `0321054522e0d741948c8139d6b91c3ec83b0cf3` | — (inventory; verifier) |
| `canon-graph/lookup/ids/STS.tsv` | M — Generated graph/lookup data | `b91bb58e671ad595edf2686ff2c139c21ef0e640` | — (inventory; verifier) |
| `canon-graph/lookup/names.tsv` | M — Generated graph/lookup data | `21121b5be744a9f79801ca4f61ad669a2d9f47cf` | — (inventory; verifier) |
| `canon-graph/lookup/parts.tsv` | M — Generated graph/lookup data | `2af3f3f40747bc2dbe2c412ade5c36224899db11` | — (inventory; verifier) |
| `canon-graph/lookup/rules.tsv` | M — Generated graph/lookup data | `107193045ba0b21b76823394b3ca93fc4e86b000` | — (inventory; verifier) |
| `canon-graph/report.json` | M — Generated graph/lookup data | `3ec548b18c00bd313af85708a499d3000cefc278` | — (inventory; verifier) |

## Additional pinned sources

| Path | Blob SHA | Scope |
|---|---|---|
| `projects/novel-starward-saga/phase-1/section-1/part-1/Chapter 004 - The Measure of a Gift.md` | `4e5889e453d20532dbda6b8cbe47f67d16d84f27` | 12–18, 48–102, 114, 208–238, 270–284, 304–338, 354–376, 412–453, 460–473, 484–500; body identity 10–129, 130–249, 250–369, 370–489, 490–584 (hash only) |
| `projects/novel-starward-saga/phase-1/section-1/part-1/Chapter 004 - The Measure of a Gift.docx` | `4ff0863267ef17b43216e324229ade2db7e23fcd` | Unchanged blob; relied on prior read-back, not re-rendered or extracted |
| `canon-graph/scripts/verify.py` | `8d7fac939c97fe96359270786014fbed1f1e7ad3` | 1–60; executed |
| `.claude/tools/manual_ledger_query.py` | `3d4b70f450a801ba4bef6a2b716788affef2e442` | Targeted validate command discovery (L710, 1500, 2694); executed |

Comparison ranges use the same line numbers at `40f24fd` for updated table cells (except the newly added role rows and archive evidence).

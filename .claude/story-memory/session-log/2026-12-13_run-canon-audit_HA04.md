# /run-canon-audit 2026-12-13: instance HA04 log

- **Instance:** HA04
- **Lane:** Harness: agents and tooling (section G of the run protocol)
- **Category:** 6 (Tools and settings)
- **Date:** 2026-12-13
- **Mode:** read-only. Scripts are read, never run. Only this log is written.
- **File group (each read in full, under `E:\Code\saga-repo\.claude\tools\`):** `area_docx_creator.py`, `area_md_creator.py`, `chapter_builder.py`, `saga_image_creator.py`, `requirements.txt`
- **Cross-checks:** scripts against `guardrail-authorized-scripts-only.md`; every call in `commands/` and `agents/`; script numbers against canon; hard-coded paths against disk; `requirements.txt` against third-party imports of all six scripts.
- **Guardrails read:** `_index.md`, `guardrail-canon-scorecard.md`, `guardrail-plan-then-auto-execution.md`, `guardrail-authorized-scripts-only.md`, `guardrail-prohibited-creative-acts.md` (in full).

## Files read

- READ IN FULL: .claude/tools/chapter_builder.py (927 lines)
- READ IN FULL: .claude/tools/area_docx_creator.py (1,732 lines)
- READ IN FULL: .claude/tools/area_md_creator.py (593 lines)
- READ IN FULL: .claude/tools/saga_image_creator.py (715 lines)
- READ IN FULL: .claude/tools/requirements.txt (17 lines)

## Findings

### HA04-F01 | Major | category 1 (the rule, Part 2, owns the sizes) | STRUCTURAL: yes
- **Where:** `.claude/skills/narration-novel-book-structure-law/SKILL.md:742` and `:744` (Rule 6.3.1b); `.claude/tools/area_docx_creator.py:408` and `:432`.
- **Evidence:** "Phase image ... centered, 4.5\" wide" and "Section image ... centered, 3.0\" wide"; icons on disk are square 1024x1024 (`projects/novel-starward-saga/phase-1/phase-icon.png`, `.../section-1/section-icon.png`).
- **Wrong:** the Title Page is "one full page" (line 739), but a 6x9 page with 1.0" top and bottom margins holds 7.0". The two square images alone are 7.5", before spacing and headings. The Section image and what follows go to a second page at every Phase and Section opening, in Area files and in Chapter files (`chapter_builder.py:279` uses the same helper). The 300x360 size of Rules 6.4.2 and 10.4.2 would be taller still (9.0"). Arithmetic from the code; the script was not run.

### HA04-F02 | Minor | category 6 | STRUCTURAL: yes
- **Where:** `.claude/tools/saga_image_creator.py:51-52` (and `:128`, `:177-178`); `narration-novel-book-structure-law/SKILL.md:820` (also `:1403`).
- **Evidence:** script "DEFAULT_PNG_WIDTH = 1024 ... DEFAULT_PNG_HEIGHT = 1024"; canon "The icon dimensions (300×360px RGBA PNG)".
- **Wrong:** no mode of the authorized generator can make the canon icon size; it makes square icons and sets no RGBA. Display widths still work, so Minor (the page effect is F01).

### HA04-F03 | Minor | category 6 | STRUCTURAL: no
- **Where:** `.claude/tools/saga_image_creator.py:129` (also `:123`).
- **Evidence:** `response_format="b64_json",` inside the loop over `("gpt-image-1", "dall-e-3")`.
- **Wrong:** by OpenAI's API documentation as known to this instance, the gpt-image models reject `response_format`, so the first model always fails and the run falls to `dall-e-3`, whose retirement OpenAI announced for 2026. `openai` mode (the script's default) is then likely to fail. Lower severity taken: the fact is external and was not verified from the repo; a failure is loud and writes nothing; `svg` mode works.

### HA04-F04 | Minor | category 6 | STRUCTURAL: no
- **Where:** `.claude/tools/area_md_creator.py:6` (also `:7`, `:157`, `:248`).
- **Evidence:** "# Rule 7.4.2 — Area Title Block Law".
- **Wrong:** in Part 2, Rule 7.4.2 is "Dependency" (skill line 1085) and 7.4.3 is "Error Handling" (1088), not "stored canonical script"; the Area Title Block rule is 7.2.2a (965), while 7.2.2 is the Area Divider.

### HA04-F05 | Minor | category 6 | STRUCTURAL: no
- **Where:** `.claude/tools/area_docx_creator.py:1233` (also `:1313-1314`, `:1340` docstring lines of `_contents_entries`/`_join_documents`).
- **Evidence:** "Chapter lines (number and title) with the Area names beneath each".
- **Wrong:** Rule 10.8.1 (skill line 1453) says "there are no Area lines under a Chapter"; `one_section=True` describes the per-Area Chapter join that Rule 10.9.1 says was removed. Output is unaffected, since Chapter files carry no Area lines.

### HA04-F06 | Info | category 6 | STRUCTURAL: no
- **Where:** `.claude/tools/area_docx_creator.py:1395-1398`; `.claude/commands/compile-phase.md:32-33`.
- **Evidence:** "The script stops, naming the Chapter, if a Chapter file is missing or stale."
- **Note:** `_phase_chapters` sees only Chapters that have Area `.docx` files or a Chapter file, so a whole-built Chapter whose pair was archived is invisible to the script and it would join without it. Step 1 of the command still tests every Chapter. Also: `chapter_builder.py` keys files by name, so a renamed Chapter would leave two `Chapter NNN` pairs and the join takes the later-sorted one.

## Checks that passed

- The scripts on disk are exactly the six of the guardrail (`tools/` also holds `.gitignore`, `requirements.txt`, `__pycache__/`).
- Every script call in `commands/` (chapter-builder, create-chapter, revise-chapter, next-area, compile-phase, compile-novel, create-image-phase, create-image-section, start-story) uses a subcommand and flags that exist. No agent file names a script.
- `chapter_builder.py` bands (50-60% characters; 55-60% per Area block, 72% stretch, 0.55 T to 0.72 T) agree with canon; its spec parser reads the `Size target` and `Budget stretch` lines of the nine Chapter Specs as written; `<!-- AREA NN -->` kept in `.md`, stripped from `.docx`; date line handled. No script enforces 1,280 to 2,400 (that is Gate 1's).
- Output roots are computed from each script's location; no stale hard-coded path.
- `requirements.txt` covers every third-party import of all six scripts (`docx`; optional `openai`, `requests`, `cairosvg`).
- Forbidden realm vocabulary (AL-6): no hit in the file group.

## Not read

None in the file group.

## For another instance

- none

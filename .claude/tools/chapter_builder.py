# ═══════════════════════════════════════════════════════════════════════════
# STARWARD SAGA — Chapter Builder (condensed Chapter .docx + .md writer)
# Authorised Novel-Output Script #6 (guardrails/tools/guardrail-authorized-scripts-only.md),
# added by author ruling on 2026-10-07 together with the /chapter-builder command, which replaces /export-chapter.
#
# What it does: writes ONE Chapter as a coupled pair, in the Novel-Part folder:
#   projects/novel-starward-saga/phase-N/section-N/part-N/Chapter NNN - <Chapter Name>.docx
#   projects/novel-starward-saga/phase-N/section-N/part-N/Chapter NNN - <Chapter Name>.md
# from one UTF-8 text file: the confirmed condensed Chapter text. The text is written by the Area Maker
# from the Chapter Spec and the Chapter's written Areas, staged in .claude/temp/, and reviewed and confirmed
# by the author; this script writes no prose, no date and no epigraph (it only typesets what it is handed).
#
# The Chapter text file, in order:
#   *Year 1247, ...*        the Chapter's date line, the first paragraph (Part 41 Area 5)
#   narration paragraphs    blank-line separated; *"..."* dialogue; ***Move*** bold-italic (Advanced and higher; Basic and Intermediate moves are *italic*); **text** bold
#   ---                     a scene break (an Area boundary). Nothing else marks an Area boundary: no Area title,
#                           no reference code. md: a "---" line. docx: a centred "*   *   *" line.
#   *Year 1247, ...*        directly after a "---": the date line of that scene, present only when the
#                           date differs from the date before it (the same date is not repeated).
# Where a scene carries its own date line the docx gives that scene's first paragraph the drop cap and small
# caps, as every Area opening has; a scene with no date line starts with no indent.
#
# Look: the same typeset as the Area files (6x9 trim, EB Garamond, the same Chapter Header Block, Title Page,
# running heads, outer-edge page numbers, date-line style, drop cap on the first narration paragraph). The
# helpers are imported from area_docx_creator.py and area_md_creator.py, so a typeset fix made there reaches
# this file with no second copy of the rules.
#
# Length gate (author ruling 2026-10-07): the condensed Chapter holds between 50% and 60% of the characters
# (spaces counted) of the Chapter's written Areas. Both sides count the narration paragraphs only: the Area
# Title Block, the Title Page and Chapter Header Block, date lines, scene breaks and line breaks are left out.
# `write` refuses a text outside the band; `measure` reports it.
# Condensed mode takes --spec-file <Chapter Spec .md> (read-only) on measure and write: a gap in the Area numbers is
# accepted only where the spec marks that Area DROPPED.
#
# TWO MODES (--mode, default condensed):
#   condensed  the original mode, for /chapter-builder: a condensed Chapter built from written Area files,
#              length gate 50%-60% of the Areas' characters. Unchanged.
#   whole      the mode for /create-chapter and /revise-chapter: a Chapter written whole, with no Area files.
#              Reads the Chapter Spec (read-only, --spec-file) for each Area block's `Size target`, `Budget stretch`
#              and number. The text carries one hidden line `<!-- AREA NN -->` at the start of every Area block of
#              the spec (in order, each exactly once). Word gate (words, not characters; date lines, markers and
#              breaks not counted): each Area block 55%-60% of its size target (an Area whose spec says
#              `Budget stretch: up to 72%` may reach 72%; none below 55%); Chapter total 0.55 T to 0.72 T,
#              T = the sum of the Area targets. `write` refuses an out-of-band text, a missing, duplicated, unknown or
#              out-of-order marker, a structure error, a Chapter that has Area files, and an existing file pair
#              without --overwrite. The .md keeps the hidden markers; the .docx carries none (stripped before
#              typesetting, no visible mark). `---` breaks are only where the text has them (the writer decides).
#
# Usage (command line; this is how /chapter-builder calls the script):
#   python .claude/tools/chapter_builder.py measure --text-file CH.txt --phase 1 --section 1 --part 1 --chapter 1
#   python .claude/tools/chapter_builder.py write --text-file CH.txt \
#       --phase 1 --section 1 --part 1 --chapter 1 \
#       --chapter-name "..." --phase-name "..." --section-name "..." --novel-part-name "..." \
#       [--first-of-phase] [--first-of-section] \
#       [--phase-epigraph-file P.txt] [--section-epigraph-file S.txt] [--output-root DIR] [--overwrite]
#   Whole mode: add  --mode whole --spec-file <Chapter Spec .md>  to measure or write (same other flags):
#   python .claude/tools/chapter_builder.py measure --mode whole --spec-file SPEC.md --text-file CH.txt \
#       --phase 1 --section 1 --part 1 --chapter 2
#   python .claude/tools/chapter_builder.py write --mode whole --spec-file SPEC.md --text-file CH.txt \
#       --phase 1 --section 1 --part 1 --chapter 2 --chapter-name "..." --phase-name "..." --section-name "..." \
#       --novel-part-name "..." [--first-of-phase] [--first-of-section] [--phase-epigraph-file P.txt] \
#       [--section-epigraph-file S.txt] [--output-root DIR] [--overwrite]
#   Whole mode, only after the author has confirmed an out-of-band count: add --accept-out-of-band to measure or write.
#     An Area block or the Chapter total outside its word band then no longer refuses; the out-of-band figures are
#     printed with a line saying the author's confirmation was given. Every other refusal (a missing or duplicated
#     marker, structure, Area files, an existing file) stays. Without the flag nothing changes.
#   Read-only read-back of a written pair (writes nothing; exit 0 when every line is PASS, 1 on any FAIL, 2 when the pair is not found):
#   python .claude/tools/chapter_builder.py check --mode whole [--spec-file SPEC.md] \
#       --phase 1 --section 1 --part 1 --chapter 2 [--chapter-name "..."] [--output-root DIR]
#     (five lines, PASS or FAIL: Chapter Header Block present; opening date line follows it; `---` scene breaks agree
#      between the .md and the .docx; .md holds one <!-- AREA NN --> marker per Area block in order and the .docx none;
#      no `Area N` title line. --mode condensed (the default) expects no marker in either file.)
#   python .claude/tools/chapter_builder.py check --deps     # only confirms python-docx imports; prints the pip line if not
#   A staged text that opens with the Chapter Header Block (and, for the first Chapter of a Phase or Section, the Title
#   Page block before it), such as a verbatim copy of a written .md, is accepted by measure and write: the block is
#   skipped before the date-line check and the counts.
#   With no arguments the script runs its self-test.
# The Chapter text file is an input kept outside projects/ (the staging folder .claude/temp/), not a script and
# not a Chapter file.
# ═══════════════════════════════════════════════════════════════════════════

import argparse
import os
import re
import shutil
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# python-docx is imported inside a guard so that `check --deps` can run, and print the install line, when it is missing.
try:
    from docx import Document
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    from docx.opc.exceptions import PackageNotFoundError

    import area_docx_creator as dx
    import area_md_creator as mdc
    _DEPS_ERROR = None
except ImportError as _exc:                      # python-docx missing: only `check --deps` can run
    _DEPS_ERROR = str(_exc)
    dx = mdc = None

    class PackageNotFoundError(Exception):
        pass

    DEFAULT_OUTPUT_ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),
                                       "projects", "novel-starward-saga")
else:
    DEFAULT_OUTPUT_ROOT = dx.DEFAULT_OUTPUT_ROOT
MIN_RATIO = 0.50
MAX_RATIO = 0.60
SCENE_BREAK = "---"
SCENE_BREAK_DOCX = "*   *   *"
_AREA_MD_RE = re.compile(r"^area-(\d{2})\.md$")
_ILLEGAL_NAME_CHARS = re.compile(r'[<>:"/\\|?*\x00-\x1f]')


# ─── PATHS ────────────────────────────────────────────────────────────────
def chapter_stem(chapter: int, chapter_name: str) -> str:
    """'Chapter 001 - The Capital Waking': the file name without its extension."""
    name = _ILLEGAL_NAME_CHARS.sub("", chapter_name or "").strip()
    return f"Chapter {chapter:03d}" + (f" - {name}" if name else "")


def get_part_dir(phase: int, section: int, part: int, output_root: str) -> str:
    return os.path.join(output_root, f"phase-{phase}", f"section-{section}", f"part-{part}")


def get_chapter_paths(phase: int, section: int, part: int, chapter: int,
                      chapter_name: str, output_root: str = DEFAULT_OUTPUT_ROOT) -> tuple:
    """(md path, docx path) of the Chapter file pair, in the Novel-Part folder."""
    base = os.path.join(get_part_dir(phase, section, part, output_root),
                        chapter_stem(chapter, chapter_name))
    return base + ".md", base + ".docx"


# ─── LENGTH GATE ──────────────────────────────────────────────────────────
def _body_paragraphs(text: str) -> list:
    """Narration paragraphs of a text: no blanks, scene breaks, headings, comments or date lines."""
    out = []
    for para in text.replace("\r\n", "\n").replace("\r", "\n").split("\n\n"):
        para = para.strip()
        if (not para or para in (SCENE_BREAK, "* * *", "***") or para.startswith(("#", "<!--"))
                or dx._date_line_text(para) is not None):
            continue
        out.append(para)
    return out


def _count(paragraphs: list) -> int:
    """Characters, spaces counted, of the paragraphs: line breaks joined as a space, emphasis marks left out."""
    return sum(len(p.replace("\n", " ").replace("*", "")) for p in paragraphs)


def area_files(phase: int, section: int, part: int, chapter: int, output_root: str) -> list:
    """(area number, path) of the written Area .md files of the Chapter, in Area order; _archive is never read."""
    folder = os.path.join(get_part_dir(phase, section, part, output_root), f"chapter-{chapter:03d}")
    return dx._sorted_numbered(folder, r"^area-(\d{2})\.md$")


def dropped_areas(spec_text: str) -> set:
    """Numbers of the Chapter Spec's Area blocks whose `Area status:` is DROPPED (a dropped Area keeps its number)."""
    dropped, cur = set(), None
    for line in spec_text.replace("\r\n", "\n").replace("\r", "\n").split("\n"):
        head = _AREA_HEAD_RE.match(line)
        if head:
            cur = int(head.group(1))
        elif _HEAD_RE.match(line):
            cur = None
        elif cur is not None and _DROPPED_RE.match(line):
            dropped.add(cur)
    return dropped


def source_length(phase: int, section: int, part: int, chapter: int, output_root: str, spec_text: str = "") -> int:
    """
    Characters of the Chapter's Areas: the narration after each Area's Reference line. A gap in the Area numbers is
    accepted only where the Chapter Spec (spec_text) marks that Area DROPPED.
    """
    files = area_files(phase, section, part, chapter, output_root)
    if not files:
        raise FileNotFoundError("no written Area .md files found for the Chapter; nothing to condense")
    numbers = [n for n, _p in files]
    missing = sorted(set(range(1, max(numbers) + 1)) - set(numbers) - dropped_areas(spec_text))
    if missing:
        raise ValueError(f"the Area files found are {numbers}; Area(s) {missing} are missing and not marked DROPPED "
                         f"in the Chapter Spec (--spec-file)")
    total = 0
    for _n, path in files:
        text = dx._read_utf8(path)
        marker = re.search(r"^\*Reference:[^\n]*\*\s*$", text, flags=re.M)
        if not marker:
            raise ValueError(f"{path} has no *Reference:* line (the Area Title Block)")
        total += _count(_body_paragraphs(text[marker.end():]))
    return total


def _strip_front(text: str) -> str:
    """
    A staged copy of a written Chapter .md (/revise-chapter) opens with the Chapter Header Block, and for the first
    Chapter of a Phase or Section with the Title Page block before it. The script prints both itself, so they are
    skipped here, before the date-line check and the counts; nothing else about the text is relaxed.
    Header block: `# STARWARD SAGA` ... `# Chapter N ...` then a `---` line. Title Page block: a `---` line, a
    `# PHASE ...` line, ... up to the next `---` line. A text that opens with its date line is returned as it is.
    """
    lines = text.replace("\r\n", "\n").replace("\r", "\n").split("\n")

    def first_nonblank(k):
        while k < len(lines) and not lines[k].strip():
            k += 1
        return k
    k = first_nonblank(0)
    if k < len(lines) and lines[k].strip() == "---":
        j = first_nonblank(k + 1)
        if j < len(lines) and re.match(r"^# PHASE\b", lines[j]):
            end = next((i for i in range(j + 1, len(lines)) if lines[i].strip() == "---"), None)
            if end is None:
                raise ValueError("the Title Page block at the top of the Chapter text has no closing --- line")
            k = first_nonblank(end + 1)
    if k < len(lines) and re.match(r"^# STARWARD SAGA\s*$", lines[k]):
        ch = next((i for i in range(k + 1, len(lines)) if re.match(r"^# Chapter \d+\b", lines[i])), None)
        end = None
        if ch is not None:
            end = next((i for i in range(ch + 1, len(lines)) if lines[i].strip()), None)
        if ch is None or end is None or lines[end].strip() != "---":
            raise ValueError("the Chapter Header Block at the top of the Chapter text is incomplete "
                             "(expected # STARWARD SAGA ... # Chapter N ... then a --- line)")
        k = end + 1
    return "\n".join(lines[k:]).lstrip("\n")


def measure(text: str, phase: int, section: int, part: int, chapter: int,
            output_root: str = DEFAULT_OUTPUT_ROOT, spec_text: str = "") -> tuple:
    """(condensed chars, source chars, ratio, in band)."""
    text = _strip_front(text)
    condensed = _count(_body_paragraphs(text))
    source = source_length(phase, section, part, chapter, output_root, spec_text)
    ratio = condensed / source if source else 0.0
    return condensed, source, ratio, MIN_RATIO <= ratio <= MAX_RATIO


# ─── TEXT STRUCTURE ───────────────────────────────────────────────────────
def _paragraphs(text: str) -> list:
    return [p.strip() for p in text.replace("\r\n", "\n").replace("\r", "\n").strip().split("\n\n") if p.strip()]


def _check_text(paras: list) -> None:
    if not paras or dx._date_line_text(paras[0]) is None:
        raise ValueError("the Chapter text must begin with its date line, e.g. *Year 1247, Ilovany, Orvil, Day 1*")
    if paras[-1] == SCENE_BREAK or paras[1:2] == [SCENE_BREAK]:
        raise ValueError("a scene break cannot open or close the Chapter text")
    for i, p in enumerate(paras):
        if p == SCENE_BREAK and (i + 1 >= len(paras) or paras[i + 1] == SCENE_BREAK):
            raise ValueError("a scene break must be followed by a scene")
    # a date line is allowed only first, or directly after a scene break
    for i, p in enumerate(paras):
        if i and dx._date_line_text(p) is not None and paras[i - 1] != SCENE_BREAK:
            raise ValueError("a date line may appear only at the top or directly after a scene break: " + p[:60])


# ─── DOCX ─────────────────────────────────────────────────────────────────
def _append_body_docx(doc, paras: list, font_name: str = None) -> None:
    font_name = font_name or dx.FONT_NAME
    after_break = False
    opening = True      # the next narration paragraph takes the drop cap (after a date line)
    for p in paras:
        if p == SCENE_BREAK:
            dx._add_paragraph(doc, SCENE_BREAK_DOCX, size=dx.BODY_SIZE, align=WD_ALIGN_PARAGRAPH.CENTER,
                              first_indent=0, space_before=12, space_after=12, font_name=font_name)
            after_break = True
            continue
        if p in dx.TIME_SKIP_MARKERS:      # Rule 6.3.5 time-skip mark inside an Area: the same asterism the Area writer prints
            dx._add_paragraph(doc, "   ⁂", size=dx.ORNAMENT_SIZE, align=WD_ALIGN_PARAGRAPH.CENTER,
                              first_indent=0, space_before=12, space_after=12, font_name=font_name)
            after_break = False
            continue
        date = dx._date_line_text(p)
        if date is not None:
            dx._add_date_line_paragraph(doc, date, font_name=font_name)
            opening = True
            after_break = False
            continue
        segments = dx._parse_inline_formatting(p)
        if opening:
            dx._add_drop_cap_paragraph(doc, segments, font_name=font_name)
            opening = False
        else:
            dx._add_inline_formatted_paragraph(doc, segments,
                                               first_indent=0 if after_break else dx.FIRST_INDENT,
                                               font_name=font_name)
        after_break = False


def build_docx(paras, phase, section, part, chapter, phase_name, section_name, novel_part_name,
               chapter_name, first_of_phase, first_of_section, phase_epigraph, section_epigraph,
               output_root):
    doc = Document()
    dx._apply_page_setup(doc)
    dx._apply_running_headers_footers(doc, chapter_name, dx.FONT_NAME)
    if first_of_phase or first_of_section:
        dx._write_title_page(doc, phase, section, phase_name, section_name,
                             section_epigraph, output_root, phase_epigraph=phase_epigraph)
    dx._write_chapter_header_block(doc, phase, section, part, chapter, phase_name, section_name,
                                   novel_part_name, chapter_name, dx.get_phase_icon_path(phase, output_root))
    _append_body_docx(doc, paras)
    return doc


# ─── MD ───────────────────────────────────────────────────────────────────
def build_md(paras, phase, section, part, chapter, phase_name, section_name, novel_part_name,
             chapter_name, first_of_phase, first_of_section, phase_epigraph, section_epigraph) -> str:
    lines = []
    if first_of_phase or first_of_section:
        lines += ["---", "", f"# PHASE {phase}" + (f" — {phase_name.upper()}" if phase_name else ""), "",
                  f"## Section {section}" + (f" — {section_name}" if section_name else ""), ""]
        for line in (phase_epigraph, section_epigraph):
            if line and line.strip():
                lines += [f"*{line.strip()}*", ""]
        lines += ["---", ""]
    lines += mdc._md_chapter_header_block(phase, section, part, chapter, phase_name, section_name,
                                          novel_part_name, chapter_name)
    lines.append("")
    for p in paras:
        lines += [p, ""]
    while lines and lines[-1] == "":
        lines.pop()
    return "\n".join(lines) + "\n"


# ─── PRIMARY ENTRY POINT ──────────────────────────────────────────────────
def _save_chapter_pair(doc, md: str, md_path: str, docx_path: str, overwrite: bool) -> None:
    """Stage both files and restore the previous pair if publication fails."""
    folder = os.path.dirname(docx_path)
    os.makedirs(folder, exist_ok=True)
    staging = tempfile.mkdtemp(prefix=".chapter-write-", dir=folder)
    files = (("chapter.docx", docx_path), ("chapter.md", md_path))
    published = []
    keep_staging = False
    try:
        doc.save(os.path.join(staging, "chapter.docx"))
        with open(os.path.join(staging, "chapter.md"), "w", encoding="utf-8", newline="\n") as fh:
            fh.write(md)
        for name, target in files:
            if overwrite and os.path.isfile(target):
                shutil.copy2(target, os.path.join(staging, name + ".previous"))
        for name, target in files:
            source = os.path.join(staging, name)
            if not overwrite:
                with open(target, "xb"):
                    pass
                published.append((name, target))
            os.replace(source, target)
            if overwrite:
                published.append((name, target))
    except BaseException:
        try:
            for name, target in reversed(published):
                backup = os.path.join(staging, name + ".previous")
                if os.path.isfile(backup):
                    os.replace(backup, target)
                else:
                    os.unlink(target)
        except OSError as error:
            keep_staging = True
            raise OSError(f"Chapter write and rollback failed. Recovery files are in {staging}") from error
        raise
    finally:
        if not keep_staging:
            shutil.rmtree(staging)


def write_chapter(phase: int, section: int, part: int, chapter: int, text: str, chapter_name: str,
                  phase_name: str = "", section_name: str = "", novel_part_name: str = "",
                  first_of_phase: bool = False, first_of_section: bool = False,
                  phase_epigraph: str = "", section_epigraph: str = "",
                  output_root: str = DEFAULT_OUTPUT_ROOT, overwrite: bool = False, spec_text: str = "") -> tuple:
    """
    Write the Chapter .md and .docx as a coupled pair into the Novel-Part folder. Returns (md path, docx path).
    Refuses, before any file is written: an empty chapter name; a Chapter text that breaks the structure above;
    a text outside the 50%-60% length band; a Phase epigraph given for a Chapter that does not open its Phase;
    a missing Phase or Section image when a Title Page is due; and an existing file unless overwrite is True
    (the command asks the author before it passes overwrite).
    """
    if not chapter_name:
        raise ValueError("a Chapter name is mandatory (Part 28 Area 18)")
    if phase_epigraph.strip() and not first_of_phase:
        raise ValueError("a Phase epigraph line is printed only with the first Chapter of a Phase")
    text = _strip_front(text)
    paras = _paragraphs(text)
    _check_text(paras)
    condensed, source, ratio, ok = measure(text, phase, section, part, chapter, output_root, spec_text)
    if not ok:
        raise ValueError(f"the condensed Chapter holds {condensed:,} of {source:,} characters "
                         f"({ratio:.1%}); it must hold {MIN_RATIO:.0%} to {MAX_RATIO:.0%}. Nothing was written.")
    md_path, docx_path = get_chapter_paths(phase, section, part, chapter, chapter_name, output_root)
    for path in (md_path, docx_path):
        if os.path.exists(path) and not overwrite:
            raise FileExistsError(f"{path} already exists; it is replaced only after the author confirms "
                                  f"(--overwrite)")
    doc = build_docx(paras, phase, section, part, chapter, phase_name, section_name, novel_part_name,
                     chapter_name, first_of_phase, first_of_section, phase_epigraph, section_epigraph,
                     output_root)
    md = build_md(paras, phase, section, part, chapter, phase_name, section_name, novel_part_name,
                  chapter_name, first_of_phase, first_of_section, phase_epigraph, section_epigraph)
    _save_chapter_pair(doc, md, md_path, docx_path, overwrite)
    return md_path, docx_path


# ─── WHOLE MODE (/create-chapter, /revise-chapter) ────────────────────────
WHOLE_MIN = 0.55
WHOLE_MAX = 0.60
WHOLE_STRETCH_MAX = 0.72
_EPS = 1e-9
_MARKER_RE = re.compile(r"^\s*<!--\s*AREA\s+(\d+)\s*-->\s*$", re.I)
_AREA_HEAD_RE = re.compile(r"^###\s+Area\s+(\d+)\b", re.I)
_HEAD_RE = re.compile(r"^#{1,3}\s")
_TARGET_RE = re.compile(r"Size target:?\*{0,2}:?\s*(\d[\d,\.]*)", re.I)
_STRETCH_RE = re.compile(r"Budget stretch:?\*{0,2}:?\s*(.+)", re.I)
_DROPPED_RE = re.compile(r"^\s*(?:-\s+)?\*{0,2}Area status:?\*{0,2}:?\s*[*`]*DROPPED\b", re.I)


def parse_spec_areas(spec_text: str) -> list:
    """[(area number, size target in words, stretch named)] of the Chapter Spec's Area blocks, in order."""
    lines = spec_text.replace("\r\n", "\n").replace("\r", "\n").split("\n")
    blocks, cur = [], None
    for line in lines:
        m = _AREA_HEAD_RE.match(line)
        if m:
            cur = {"n": int(m.group(1)), "target": None, "stretch": False}
            blocks.append(cur)
            continue
        if _HEAD_RE.match(line):
            cur = None
            continue
        if cur is None:
            continue
        t = _TARGET_RE.search(line)
        if t and cur["target"] is None:
            cur["target"] = int(float(t.group(1).replace(",", "").rstrip(".")))
        st = _STRETCH_RE.search(line)
        if st:
            cur["stretch"] = st.group(1).strip().lower().lstrip("*_ ").startswith("up to")
    if not blocks:
        raise ValueError("the Chapter Spec has no '### Area NN' blocks")
    for b in blocks:
        if not b["target"]:
            raise ValueError(f"Area {b['n']:02d} of the Chapter Spec has no '- **Size target:** N words' line")
    nums = [b["n"] for b in blocks]
    if len(set(nums)) != len(nums):
        raise ValueError(f"the Chapter Spec repeats an Area block number: {nums}")
    return [(b["n"], b["target"], b["stretch"]) for b in blocks]


def _tokens(text: str) -> list:
    """Paragraph tokens ('marker', n) or ('para', text); a marker line is its own token wherever it sits."""
    out = []
    for para in text.replace("\r\n", "\n").replace("\r", "\n").strip().split("\n\n"):
        buf = []
        for line in para.split("\n"):
            m = _MARKER_RE.match(line)
            if m:
                if "\n".join(buf).strip():
                    out.append(("para", "\n".join(buf).strip()))
                buf = []
                out.append(("marker", int(m.group(1))))
            else:
                buf.append(line)
        if "\n".join(buf).strip():
            out.append(("para", "\n".join(buf).strip()))
    return out


def _words(para: str) -> int:
    return sum(1 for w in para.replace("*", "").split() if re.search(r"\w", w))


def area_file_names(phase: int, section: int, part: int, chapter: int, output_root: str) -> list:
    """Names of Area files (area-NN.md or .docx) in the Chapter's per-Area folder; a whole-built Chapter has none."""
    folder = os.path.join(get_part_dir(phase, section, part, output_root), f"chapter-{chapter:03d}")
    if not os.path.isdir(folder):
        return []
    return sorted(n for n in os.listdir(folder) if re.match(r"^area-\d{2}\.(md|docx)$", n))


def measure_whole(text: str, spec_text: str, phase: int = 0, section: int = 0, part: int = 0, chapter: int = 0,
                  output_root: str = DEFAULT_OUTPUT_ROOT, accept_out_of_band: bool = False) -> dict:
    """
    Every whole-mode check. Returns a dict; result['ok'] is True only when all of them pass.
    With accept_out_of_band (the author's confirmation, --accept-out-of-band) an Area block or a Chapter total that is
    outside its word band no longer fails the result; result['accepted'] is then True when a band was in fact missed.
    A missing or duplicated marker, a structure error and Area files still fail.
    """
    text = _strip_front(text)
    spec = parse_spec_areas(spec_text)
    spec_nums = [n for n, _t, _s in spec]
    toks = _tokens(text)
    markers = [v for k, v in toks if k == "marker"]
    errors = []
    if markers != spec_nums:
        for n in spec_nums:
            c = markers.count(n)
            if c == 0:
                errors.append(f"marker <!-- AREA {n:02d} --> is missing")
            elif c > 1:
                errors.append(f"marker <!-- AREA {n:02d} --> appears {c} times")
        for n in sorted(set(markers) - set(spec_nums)):
            errors.append(f"marker <!-- AREA {n:02d} --> is not an Area block of the Chapter Spec")
        if not errors:
            errors.append(f"markers are out of order: found {markers}, the Chapter Spec runs {spec_nums}")
    counts = {n: 0 for n in spec_nums}
    cur, stray = None, 0
    for kind, v in toks:
        if kind == "marker":
            cur = v
            continue
        if v == SCENE_BREAK or dx._date_line_text(v) is not None or v.startswith("#"):
            continue
        w = _words(v)
        if cur is None:
            stray += w
        elif cur in counts:
            counts[cur] += w
    if stray:
        errors.append(f"{stray} words sit before the first Area marker")
    rows = []
    for n, target, stretch in spec:
        words = counts[n]
        ratio = words / target
        top = WHOLE_STRETCH_MAX if stretch else WHOLE_MAX
        ok = WHOLE_MIN - _EPS <= ratio <= top + _EPS
        rows.append({"n": n, "target": target, "words": words, "ratio": ratio, "stretch": stretch, "top": top,
                     "ok": ok})
    T = sum(r["target"] for r in rows)
    total = sum(r["words"] for r in rows)
    total_ok = WHOLE_MIN * T - _EPS <= total <= WHOLE_STRETCH_MAX * T + _EPS
    structure = None
    try:
        _check_text([v for k, v in toks if k == "para"])
    except ValueError as exc:
        structure = str(exc)
    areas = area_file_names(phase, section, part, chapter, output_root) if phase else []
    band_ok = all(r["ok"] for r in rows) and total_ok
    ok = not errors and (band_ok or accept_out_of_band) and structure is None and not areas
    return {"rows": rows, "T": T, "total": total, "ratio": total / T, "total_ok": total_ok,
            "marker_errors": errors, "structure_error": structure, "area_files": areas, "ok": ok,
            "band_ok": band_ok, "accepted": bool(accept_out_of_band and not band_ok)}


def format_whole(res: dict) -> str:
    out = [f"{'Area':<6}{'target':>8}{'words':>8}{'ratio':>8}  band"]
    miss = "OUT OF BAND (accepted)" if res.get("accepted") else "OUT OF BAND"
    for r in res["rows"]:
        band = f"{WHOLE_MIN:.0%}-{r['top']:.0%}" + (" (stretch)" if r["stretch"] else "")
        out.append(f"{r['n']:02d}    {r['target']:>8,}{r['words']:>8,}{r['ratio']:>8.1%}  {band}  "
                   + ("PASS" if r["ok"] else miss))
    out.append(f"Chapter: {res['total']:,} words of T = {res['T']:,} ({res['ratio']:.1%}); allowed "
               f"{WHOLE_MIN * res['T']:,.0f} to {WHOLE_STRETCH_MAX * res['T']:,.0f} words: "
               + ("PASS" if res["total_ok"] else miss))
    if res.get("accepted"):
        out.append("out-of-band figures accepted: the author's confirmation was given (--accept-out-of-band)")
    for e in res["marker_errors"]:
        out.append("markers: " + e)
    if res["structure_error"]:
        out.append("structure: " + res["structure_error"])
    if res["area_files"]:
        out.append("area files exist for the Chapter (a whole-built Chapter has none): "
                   + ", ".join(res["area_files"]))
    out.append("result: " + ("PASS" if res["ok"] else "FAIL"))
    return "\n".join(out)


def write_chapter_whole(phase: int, section: int, part: int, chapter: int, text: str, spec_text: str,
                        chapter_name: str, phase_name: str = "", section_name: str = "", novel_part_name: str = "",
                        first_of_phase: bool = False, first_of_section: bool = False,
                        phase_epigraph: str = "", section_epigraph: str = "",
                        output_root: str = DEFAULT_OUTPUT_ROOT, overwrite: bool = False,
                        accept_out_of_band: bool = False) -> tuple:
    """
    Write a whole-built Chapter pair. Refuses, before any file is written, everything measure_whole reports as a
    failure (band, markers, structure, Area files) plus the checks of write_chapter (name, epigraph, existing files).
    With accept_out_of_band (--accept-out-of-band, the author's confirmation) a word band that is missed no longer
    refuses; every other refusal stays. The .md keeps the hidden Area markers; the .docx has them stripped.
    Returns (md path, docx path).
    """
    if not chapter_name:
        raise ValueError("a Chapter name is mandatory (Part 28 Area 18)")
    if phase_epigraph.strip() and not first_of_phase:
        raise ValueError("a Phase epigraph line is printed only with the first Chapter of a Phase")
    text = _strip_front(text)
    res = measure_whole(text, spec_text, phase, section, part, chapter, output_root, accept_out_of_band)
    if not res["ok"]:
        raise ValueError("the Chapter text fails the whole-mode checks. Nothing was written.\n" + format_whole(res))
    toks = _tokens(text)
    md_paras = [("<!-- AREA %02d -->" % v) if k == "marker" else v for k, v in toks]
    docx_paras = [v for k, v in toks if k == "para"]
    md_path, docx_path = get_chapter_paths(phase, section, part, chapter, chapter_name, output_root)
    for path in (md_path, docx_path):
        if os.path.exists(path) and not overwrite:
            raise FileExistsError(f"{path} already exists; it is replaced only after the author confirms "
                                  f"(--overwrite)")
    doc = build_docx(docx_paras, phase, section, part, chapter, phase_name, section_name, novel_part_name,
                     chapter_name, first_of_phase, first_of_section, phase_epigraph, section_epigraph,
                     output_root)
    md = build_md(md_paras, phase, section, part, chapter, phase_name, section_name, novel_part_name,
                  chapter_name, first_of_phase, first_of_section, phase_epigraph, section_epigraph)
    _save_chapter_pair(doc, md, md_path, docx_path, overwrite)
    return md_path, docx_path


# ─── CHECK (read-only read-back of a written Chapter pair) ────────────────
_MD_HEADER_RES = [re.compile(p) for p in (r"^# STARWARD SAGA\s*$", r"^## Phase \d+\b", r"^## Section \d+\b",
                                          r"^## Part \d+\b", r"^# Chapter \d+\b")]
_AREA_TITLE_RE = re.compile(r"^(?:#{1,6}\s*)?Area\s+\d+\b(?:\s*[—–-].*)?$", re.I)


def check_deps() -> tuple:
    """(ok, message): python-docx imports, or the pip install line. Reads and writes nothing."""
    try:
        import docx  # noqa: F401
    except ImportError:
        return False, 'python-docx is NOT installed. Install it with:  pip install "python-docx>=1.1.0"'
    return True, "python-docx: OK (import docx succeeds)"


def find_chapter_pair(phase: int, section: int, part: int, chapter: int, chapter_name: str,
                      output_root: str) -> tuple:
    """(md path, docx path) of the written Chapter pair in the Novel-Part folder; raises when not exactly one each."""
    folder = get_part_dir(phase, section, part, output_root)
    names = os.listdir(folder) if os.path.isdir(folder) else []
    found = []
    for ext in (".md", ".docx"):
        if chapter_name:
            want = chapter_stem(chapter, chapter_name) + ext
            hits = [n for n in names if n == want]
        else:
            hits = sorted(n for n in names
                          if re.match(r"^Chapter %03d(?: - .+)?%s$" % (chapter, re.escape(ext)), n))
        if len(hits) != 1:
            raise FileNotFoundError(f"expected exactly one 'Chapter {chapter:03d}*{ext}' in {folder}; found {len(hits)}")
        found.append(os.path.join(folder, hits[0]))
    return found[0], found[1]


def _md_split(text: str) -> tuple:
    """(header found, body lines, note): the .md split after the Chapter Header Block (`---` closes it)."""
    lines = text.replace("\r\n", "\n").replace("\r", "\n").split("\n")
    nonblank = [(i, l) for i, l in enumerate(lines) if l.strip()]
    for k, (_i, line) in enumerate(nonblank):
        if not _MD_HEADER_RES[0].match(line):
            continue
        seq = nonblank[k:k + 5]
        if len(seq) < 5 or not all(rx.match(s[1]) for rx, s in zip(_MD_HEADER_RES, seq)):
            return False, lines, "the header lines (# STARWARD SAGA, ## Phase, ## Section, ## Part, # Chapter) are incomplete or out of order"
        after = nonblank[k + 5:k + 6]
        if not after or after[0][1].strip() != "---":
            return False, lines[seq[-1][0] + 1:], "no --- line closes the Chapter Header Block"
        return True, lines[after[0][0] + 1:], ""
    return False, lines, "no '# STARWARD SAGA' line"


def _docx_split(texts: list) -> tuple:
    """(header found, body paragraph texts, note): the .docx split after the 'Chapter NNN' paragraph."""
    for i in range(len(texts) - 5):
        if (texts[i].strip() == "STARWARD SAGA" and texts[i + 1].startswith("PHASE ")
                and texts[i + 2].startswith("SECTION ") and texts[i + 3].startswith("PART ")
                and not texts[i + 4].strip() and re.match(r"^Chapter \d{3}\b", texts[i + 5])):
            return True, texts[i + 6:], ""
    return False, texts, "no STARWARD SAGA / PHASE / SECTION / PART / Chapter NNN paragraphs in that order"


def _header_labels(lines):
    labels = []
    for line in lines:
        clean = re.sub(r"^#+\s*|\s*<!--.*?-->\s*$", "", line).strip()
        match = re.fullmatch(r"(Phase|Section|Part|Chapter)\s+(\d+)(?:\s+[-–—]\s+(.*))?",
                             clean, re.IGNORECASE)
        if match:
            level, number, title = match.groups()
            labels.append((level.casefold(), int(number), (title or "").casefold()))
    return labels


def _body_entries(paragraphs, markdown):
    entries = []
    for text in paragraphs:
        text = text.strip()
        if not text:
            continue
        if text == (SCENE_BREAK if markdown else SCENE_BREAK_DOCX):
            entries.append(("scene break", ""))
        elif (text in dx.TIME_SKIP_MARKERS if markdown else text == dx.ORNAMENT):
            entries.append(("time skip", ""))
        else:
            date = dx._date_line_text(text if markdown else f"*{text}*")
            if date is not None:
                entries.append(("date", " ".join(date.split())))
            else:
                if markdown:
                    text = "".join(segment[0] for segment in dx._parse_inline_formatting(text))
                entries.append(("prose", " ".join(text.split())))
    return entries


def check_chapter(md_path: str, docx_path: str, mode: str = "condensed", spec_text: str = "") -> list:
    """
    Read the written pair back and return [(name, ok, detail)]. Writes nothing.
    mode whole: the .md must hold one <!-- AREA NN --> marker per Area block, in order (against the Chapter Spec's
    block numbers when spec_text is given), and the .docx none. mode condensed: neither file holds a marker.
    """
    markdown = dx._read_utf8(md_path)
    md_ok, md_body, md_note = _md_split(markdown)
    texts = [p.text for p in Document(docx_path).paragraphs]
    dx_ok, dx_body, dx_note = _docx_split(texts)
    out = []

    # 1. Chapter Header Block present in both files
    notes = [f"{n}: {note}" for n, ok, note in (("md", md_ok, md_note), ("docx", dx_ok, dx_note)) if not ok]
    out.append(("Chapter Header Block present (md and docx)", not notes,
                "; ".join(notes) if notes else "both files open with it"))

    # 2. the opening date line follows the block
    def md_first():
        for line in md_body:
            if line.strip() and not _MARKER_RE.match(line):
                return line.strip()
        return ""
    md_date = md_first() if md_ok else ""
    dx_first = next((t.strip() for t in dx_body if t.strip()), "") if dx_ok else ""
    dx_date = dx_first
    date_ok = (md_ok and dx_ok and dx._date_line_text(md_date) is not None
               and dx._date_line_text("*" + dx_date + "*") is not None)
    if not (md_ok and dx_ok):
        date_detail = "cannot place the date line without the header block in both files"
    elif date_ok:
        date_detail = "md and docx: " + dx_date
    else:
        date_detail = f"md first line {md_date[:60]!r}; docx first paragraph {dx_date[:60]!r}"
    out.append(("opening date line follows the header block", date_ok, date_detail))

    # 3. scene breaks agree
    md_breaks = sum(1 for l in md_body if l.strip() == SCENE_BREAK)
    dx_breaks = sum(1 for t in dx_body if t.strip() == SCENE_BREAK_DOCX)
    out.append(("scene breaks agree", md_breaks == dx_breaks, f"md {md_breaks} '---', docx {dx_breaks} '{SCENE_BREAK_DOCX}'"))

    # 4. Area markers: md one per block in order; docx none
    md_marks = [int(m.group(1)) for m in (_MARKER_RE.match(l) for l in md_body) if m]
    dx_marks = [t for t in texts if "<!--" in t or re.match(r"^\s*AREA\s+\d+\s*$", t, re.I)]
    if mode == "whole":
        want = [n for n, _t, _s in parse_spec_areas(spec_text)] if spec_text else None
        ordered = bool(md_marks) and md_marks == sorted(set(md_marks))
        md_good = (md_marks == want) if want is not None else ordered
        mdetail = "md markers " + (", ".join("%02d" % n for n in md_marks) or "none")
        if want is not None and not md_good:
            mdetail += " (Chapter Spec runs " + ", ".join("%02d" % n for n in want) + ")"
        elif want is None and not md_good:
            mdetail += " (expected one per Area block, ascending, none repeated)"
    else:
        md_good = not md_marks
        mdetail = "condensed Chapter: md markers " + (", ".join("%02d" % n for n in md_marks) or "none")
    out.append(("Area markers: md one per Area block in order, docx none", md_good and not dx_marks,
                mdetail + f"; docx markers {len(dx_marks)}"))

    # 5. no Area N title line
    md_titles = [l.strip() for l in md_body if _AREA_TITLE_RE.match(l.strip())]
    dx_titles = [t.strip() for t in dx_body if _AREA_TITLE_RE.match(t.strip())]
    out.append(("no 'Area N' title line", not md_titles and not dx_titles,
                f"md {len(md_titles)}, docx {len(dx_titles)}" + (": " + (md_titles + dx_titles)[0][:60]
                                                                if md_titles or dx_titles else "")))
    if md_ok and dx_ok:
        md_lines = markdown.split("\n")
        md_front = [line for line in md_lines[:len(md_lines) - len(md_body)] if line.strip()]
        dx_front = [line for line in texts[:len(texts) - len(dx_body)] if line.strip()]
        headers_match = _header_labels(md_front[-6:-1]) == _header_labels(dx_front[-5:])
        out.append(("chapter header values agree", headers_match, "phase, section, part and chapter"))
        md_entries = _body_entries((v for k, v in _tokens("\n".join(md_body)) if k == "para"), True)
        dx_entries = _body_entries(dx_body, False)
        mismatch = next((i for i, pair in enumerate(zip(md_entries, dx_entries), 1)
                         if pair[0] != pair[1]), None)
        if mismatch is not None:
            detail = f"first difference at body entry {mismatch} ({md_entries[mismatch - 1][0]} in Markdown, {dx_entries[mismatch - 1][0]} in DOCX)"
        else:
            detail = f"Markdown {len(md_entries)} entries, DOCX {len(dx_entries)} entries"
        out.append(("body text and structure agree", md_entries == dx_entries, detail))
    return out


# ─── COMMAND LINE ─────────────────────────────────────────────────────────
def _build_parser():
    parser = argparse.ArgumentParser(
        prog="chapter_builder.py", allow_abbrev=False,
        description="Starward Saga Chapter writer, condensed mode (default) and whole mode (authorized script 6, "
                    "guardrails/tools/guardrail-authorized-scripts-only.md). With no arguments it runs the self-test.")
    sub = parser.add_subparsers(dest="command", required=True)
    for name, help_ in (("measure", "report the text's length (condensed: against the Areas; whole: word bands per Area block)"),
                        ("write", "write the Chapter .md and .docx into the Novel-Part folder")):
        s = sub.add_parser(name, allow_abbrev=False, help=help_)
        s.add_argument("--mode", choices=("condensed", "whole"), default="condensed",
                       help="condensed (default, /chapter-builder: condensed from written Area files) or whole "
                            "(/create-chapter: a Chapter written whole, word bands checked against --spec-file)")
        s.add_argument("--spec-file", default="",
                       help="the Chapter Spec .md (read-only): whole mode, Area size targets and stretches; "
                            "condensed mode, the Areas marked DROPPED")
        s.add_argument("--text-file", required=True,
                       help="UTF-8 file holding the confirmed Chapter text (whole mode: with <!-- AREA NN --> markers)")
        for field in ("phase", "section", "part", "chapter"):
            s.add_argument("--" + field, type=int, required=True)
        s.add_argument("--output-root", default=DEFAULT_OUTPUT_ROOT)
        s.add_argument("--accept-out-of-band", action="store_true",
                       help="whole mode only, after the author has confirmed: an Area block or the Chapter total "
                            "outside its word band no longer refuses (measure reports it); the figures are printed")
        if name == "write":
            for field in ("chapter-name", "phase-name", "section-name", "novel-part-name"):
                s.add_argument("--" + field, default="")
            s.add_argument("--first-of-phase", action="store_true")
            s.add_argument("--first-of-section", action="store_true")
            s.add_argument("--phase-epigraph", default="")
            s.add_argument("--phase-epigraph-file", default="")
            s.add_argument("--section-epigraph", default="")
            s.add_argument("--section-epigraph-file", default="")
            s.add_argument("--overwrite", action="store_true",
                           help="replace an existing Chapter file (after the author has confirmed)")
    c = sub.add_parser("check", allow_abbrev=False,
                       help="read-only: read a written Chapter .md and .docx back and report PASS or FAIL per check; "
                            "with --deps only confirm python-docx imports")
    c.add_argument("--deps", action="store_true",
                   help="only confirm python-docx imports; print the pip install line if it does not (no other argument)")
    c.add_argument("--mode", choices=("condensed", "whole"), default="condensed",
                   help="whole: the .md must hold one <!-- AREA NN --> marker per Area block, in order")
    c.add_argument("--spec-file", default="",
                   help="whole mode, optional: the Chapter Spec .md; the markers are then compared with its Area blocks")
    for field in ("phase", "section", "part", "chapter"):
        c.add_argument("--" + field, type=int, default=None)
    c.add_argument("--chapter-name", default="",
                   help="optional: pick the pair by name; without it the one 'Chapter NNN*' pair of the Novel-Part folder")
    c.add_argument("--output-root", default=DEFAULT_OUTPUT_ROOT)
    return parser


def main(argv=None) -> int:
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, ValueError):
            pass
    argv = sys.argv[1:] if argv is None else list(argv)
    if not argv:
        if _DEPS_ERROR:
            print("refused: " + check_deps()[1], file=sys.stderr)
            return 2
        _self_test()
        return 0
    parser = _build_parser()
    args = parser.parse_args(argv)
    if args.command == "check" and args.deps:
        ok, message = check_deps()
        print(message)
        return 0 if ok else 1
    if _DEPS_ERROR:
        print("refused: " + check_deps()[1], file=sys.stderr)
        return 2
    if args.command == "check":
        for field in ("phase", "section", "part", "chapter"):
            if getattr(args, field) is None:
                parser.error("check needs --phase, --section, --part and --chapter (or only --deps)")
        root = os.path.abspath(args.output_root)
        try:
            md_path, docx_path = find_chapter_pair(args.phase, args.section, args.part, args.chapter,
                                                   args.chapter_name, root)
            spec_text = dx._read_utf8(args.spec_file) if (args.mode == "whole" and args.spec_file) else ""
            results = check_chapter(md_path, docx_path, args.mode, spec_text)
        except (FileNotFoundError, ValueError, PackageNotFoundError) as exc:
            print("refused: " + str(exc), file=sys.stderr)
            return 2
        for name, ok, detail in results:
            print(("PASS" if ok else "FAIL") + "  " + name + ": " + detail)
        all_ok = all(ok for _n, ok, _d in results)
        print("result: " + ("PASS" if all_ok else "FAIL"))
        return 0 if all_ok else 1
    if args.mode == "whole" and not args.spec_file:
        parser.error("--mode whole needs --spec-file <Chapter Spec path>")
    if args.accept_out_of_band and args.mode != "whole":
        parser.error("--accept-out-of-band applies only to --mode whole")
    root = os.path.abspath(args.output_root)
    try:
        text = dx._read_utf8(args.text_file)
        spec_text = dx._read_utf8(args.spec_file) if args.spec_file else ""
        if args.command == "measure" and args.mode == "whole":
            res = measure_whole(text, spec_text, args.phase, args.section, args.part, args.chapter, root,
                                args.accept_out_of_band)
            print(format_whole(res))
            return 0 if res["ok"] else 1
        if args.command == "measure":
            condensed, source, ratio, ok = measure(text, args.phase, args.section, args.part, args.chapter, root,
                                                   spec_text)
            print(f"condensed: {condensed:,} characters (spaces counted)")
            print(f"Areas:     {source:,} characters")
            print(f"ratio:     {ratio:.1%} (band {MIN_RATIO:.0%} to {MAX_RATIO:.0%})")
            print("result: " + ("IN BAND" if ok else "OUT OF BAND"))
            return 0 if ok else 1

        def _given(inline, file_):
            value = (dx._read_utf8(file_) if file_ else inline).strip()
            return "" if value.lower() == "unset" else value
        extra = (spec_text,) if args.mode == "whole" else ()
        more = ({"accept_out_of_band": args.accept_out_of_band} if args.mode == "whole"
                else {"spec_text": spec_text})
        md_path, docx_path = (write_chapter_whole if args.mode == "whole" else write_chapter)(
            args.phase, args.section, args.part, args.chapter, text, *extra, args.chapter_name,
            phase_name=args.phase_name, section_name=args.section_name, novel_part_name=args.novel_part_name,
            first_of_phase=args.first_of_phase, first_of_section=args.first_of_section,
            phase_epigraph=_given(args.phase_epigraph, args.phase_epigraph_file),
            section_epigraph=_given(args.section_epigraph, args.section_epigraph_file),
            output_root=root, overwrite=args.overwrite, **more)
        if args.mode == "whole" and args.accept_out_of_band:
            res = measure_whole(text, spec_text, args.phase, args.section, args.part, args.chapter, root, True)
            print(format_whole(res) if res["accepted"]
                  else "--accept-out-of-band was given, but every word band was met; it was not needed")
        print("wrote: " + os.path.abspath(md_path))
        print("wrote: " + os.path.abspath(docx_path))
        return 0
    except (FileExistsError, FileNotFoundError, ValueError, PackageNotFoundError) as exc:
        print("refused: " + str(exc), file=sys.stderr)
        return 2


# ─── SELF-TEST ────────────────────────────────────────────────────────────
def _self_test() -> None:
    import tempfile
    print("Starward Saga Chapter Builder — authorized script 6")
    with tempfile.TemporaryDirectory() as tmp:
        cdir = os.path.join(get_part_dir(1, 1, 1, tmp), "chapter-001")
        os.makedirs(cdir)
        for n in (1, 2):
            with open(os.path.join(cdir, f"area-{n:02d}.md"), "w", encoding="utf-8") as fh:
                fh.write(f"## Area {n} — X\n*Reference: 1.1.1.001.0{n}*\n\n*Year 1247, A, B, Day 1*\n\n"
                         + ("word " * 100).strip() + "\n\n" + ("more " * 100).strip() + "\n")
        dl = "*Year 1247, A, B, Day 1*"
        text = f"{dl}\n\n" + ("word " * 115).strip() + "\n\n---\n\n" + ("tale " * 115).strip()
        text2 = f"{dl}\n\n" + ("word " * 115).strip() + "\n\n---\n\n*Year 1247, A, B, Day 2*\n\n" + ("tale " * 115).strip()
        short = f"{dl}\n\nshort."
        refused = False
        try:
            write_chapter(1, 1, 1, 1, short, "C", output_root=tmp)
        except ValueError:
            refused = True
        md_path, docx_path = write_chapter(1, 1, 1, 1, text2, "The Test", "P", "S", "N", output_root=tmp)
        ps = Document(docx_path).paragraphs
        texts = [p.text for p in ps]
        i = texts.index("Year 1247, A, B, Day 2")
        d1 = texts.index("Year 1247, A, B, Day 1")
        ok = (refused and md_path.replace("\\", "/").endswith("part-1/Chapter 001 - The Test.md")
              and docx_path.replace("\\", "/").endswith("part-1/Chapter 001 - The Test.docx")
              and texts.count(SCENE_BREAK_DOCX) == 1
              and ps[d1 + 1].runs[0].font.size.pt == dx.DROP_CAP_SIZE
              and ps[i + 1].runs[0].font.size.pt == dx.DROP_CAP_SIZE
              and not any(t.startswith("Area ") for t in texts)
              and "---" in open(md_path, encoding="utf-8").read()
              and measure(text, 1, 1, 1, 1, tmp)[3])
        print("Chapter file sample test:", "PASS" if ok else "FAIL")
        if not ok:
            sys.exit(1)
    _self_test_whole()


def _self_test_whole() -> None:
    from unittest.mock import patch
    spec = ("# Chapter\n**Chapter size target (words):** 1,000\n**Build mode:** whole\n\n"
            "### Area 01 — A\n**Pacing (planned):** Slow\n- **Size target:** 400 words\n- **Budget stretch:** none\n\n"
            "### Area 02 — B\n**Pacing (planned):** Fast\n- **Size target:** 400 words\n"
            "- **Budget stretch:** up to 72% (the fight runs long)\n\n"
            "### Area 03 — C\n**Pacing (planned):** Medium\n- **Size target:** 200 words\n- **Budget stretch:** none\n")

    def words(n, w="word"):
        return " ".join([w] * n)
    d1, d2 = "*Year 1247, A, B, Day 1*", "*Year 1247, A, B, Day 2*"
    # A1 = 220 (55%), A2 = 280 (70%, stretch), A3 = 120 (60%); total 620 of T=1000 (62%)
    good = (f"<!-- AREA 01 -->\n{d1}\n\n{words(110)}\n\n{words(110, 'tale')}\n\n<!-- AREA 02 -->\n{words(140, 'more')}\n\n"
            f"---\n\n{d2}\n\n{words(140, 'fight')}\n\n<!-- AREA 03 -->\n{words(120, 'end')}\n")
    with tempfile.TemporaryDirectory() as tmp:
        def refused(**kw):
            try:
                write_chapter_whole(1, 1, 1, 2, kw.pop("text", good), spec, "The Whole", output_root=tmp, **kw)
            except (ValueError, FileExistsError):
                return True
            return False
        res = measure_whole(good, spec, 1, 1, 1, 2, tmp)
        no_stretch_spec = spec.replace("up to 72% (the fight runs long)", "none")
        stretch_parsed = [r["stretch"] for r in res["rows"]] == [False, True, False]
        out_of_band = measure_whole(good, no_stretch_spec, 1, 1, 1, 2, tmp)["ok"] is False   # 70% needs the stretch
        r_band = refused(text=good.replace(words(120, "end"), words(40, "end")))             # Area 03 at 20%
        r_missing = refused(text=good.replace("<!-- AREA 03 -->\n", ""))
        r_dup = refused(text=good + "\n<!-- AREA 03 -->\n" + words(5))
        r_order = refused(text=good.replace("<!-- AREA 02 -->", "<!-- AREA 09 -->"))
        r_open = refused(text=good.replace(d1 + "\n\n", "", 1))                             # opening date line gone
        r_total = refused(text=good.replace(words(140, "fight"), words(250, "fight")))      # Area 02 over 72%
        os.makedirs(os.path.join(get_part_dir(1, 1, 1, tmp), "chapter-002"))
        open(os.path.join(get_part_dir(1, 1, 1, tmp), "chapter-002", "area-01.md"), "w").close()
        r_areas = refused()
        os.remove(os.path.join(get_part_dir(1, 1, 1, tmp), "chapter-002", "area-01.md"))
        md_path, docx_path = write_chapter_whole(1, 1, 1, 2, good, spec, "The Whole", "P", "S", "N", output_root=tmp)
        r_exists = refused()
        md = open(md_path, encoding="utf-8").read()
        texts = [p.text for p in Document(docx_path).paragraphs]
        ps = Document(docx_path).paragraphs
        i2 = texts.index("Year 1247, A, B, Day 2")
        checks = check_chapter(md_path, docx_path, "whole", spec)
        check_ok = all(c[1] for c in checks)
        for changed in (md.replace("Day 1*", "Day 3*", 1),
                        md.replace("word word", "different prose", 1),
                        md.replace("The Whole", "Different Chapter", 1),
                        md.replace(f"\n---\n\n{d2}", f"\n{d2}", 1) + "\n---\n"):
            with open(md_path, "w", encoding="utf-8") as fh:
                fh.write(changed)
            check_ok = check_ok and not all(c[1] for c in check_chapter(md_path, docx_path, "whole", spec))
        with open(md_path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(md)
        with open(docx_path, "rb") as fh:
            original_docx = fh.read()
        replace = os.replace

        def fail_md_publish(source, target):
            if os.path.basename(source) == "chapter.md":
                raise PermissionError("test failure between publishing the two files")
            return replace(source, target)

        try:
            with patch.object(os, "replace", side_effect=fail_md_publish):
                write_chapter_whole(1, 1, 1, 2, good.replace("word word", "new prose", 1),
                                    spec, "The Whole", output_root=tmp, overwrite=True)
            rollback_ok = False
        except PermissionError:
            with open(docx_path, "rb") as fh:
                rollback_ok = fh.read() == original_docx and dx._read_utf8(md_path) == md
        staged_copy_ok = measure_whole(md, spec, 1, 1, 1, 2, tmp)["ok"]          # verbatim copy with its header block
        low = good.replace(words(120, "end"), words(40, "end"))
        flag_ok = (measure_whole(low, spec, 1, 1, 1, 2, tmp, True)["ok"]
                   and not measure_whole(low, spec, 1, 1, 1, 2, tmp)["ok"])
        try:
            write_chapter_whole(1, 1, 1, 2, low.replace("<!-- AREA 03 -->\n", ""), spec, "The Whole", output_root=tmp,
                                overwrite=True, accept_out_of_band=True)
            flag_still_refuses = False
        except ValueError:
            flag_still_refuses = True
        write_chapter_whole(1, 1, 1, 2, low, spec, "The Whole", output_root=tmp, overwrite=True,
                            accept_out_of_band=True)
        ok = (res["ok"] and stretch_parsed and out_of_band and r_band and r_missing and r_dup and r_order
              and r_open and r_total and r_areas and r_exists
              and check_ok and rollback_ok and staged_copy_ok and flag_ok and flag_still_refuses
              and all(f"<!-- AREA {n:02d} -->" in md for n in (1, 2, 3))
              and not any("AREA" in t for t in texts)
              and texts.count(SCENE_BREAK_DOCX) == 1
              and ps[i2 + 1].runs[0].font.size.pt == dx.DROP_CAP_SIZE)
        print("Whole-mode sample test:", "PASS" if ok else "FAIL")
        if not ok:
            print(format_whole(res))
            print(dict(stretch_parsed=stretch_parsed, out_of_band=out_of_band, r_band=r_band, r_missing=r_missing,
                       r_dup=r_dup, r_order=r_order, r_open=r_open, r_total=r_total, r_areas=r_areas,
                       r_exists=r_exists))
            sys.exit(1)


if __name__ == "__main__":
    sys.exit(main())

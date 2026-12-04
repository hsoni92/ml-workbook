#!/usr/bin/env python3
"""Turn pdftotext output from BITS Deep Learning class-note PDFs into readable Markdown."""

from __future__ import annotations

import re

COPYRIGHT_RE = re.compile(
    r"©\s*Birla Institute of Technology.*",
    re.IGNORECASE | re.DOTALL,
)
PAGE_FOOTER_RE = re.compile(
    r"^Deep Learning\s*\|\s*Class Notes\s+\d+\s*$",
    re.IGNORECASE,
)
ECOM_PAGE_FOOTER_RE = re.compile(r"^BITS Pilani Digital.*$", re.IGNORECASE)
MODULE_HDR_RE = re.compile(r"^MODULE\s+(\d+)\s*·\s*(.+?)\s*$", re.IGNORECASE)
PART_RE = re.compile(
    r"^PART\s+([A-Z])\s*·\s*(.+?)\s*$",
    re.IGNORECASE,
)
TOC_PART_RE = re.compile(
    r"^([A-D])\s{2,}(.+?)(?:\s{2,}\d{2})?\s*$",
)
TOC_TOPIC_RE = re.compile(
    r"^(\d+)\s{2,}(.+?)(?:\s{2,}\d{2})?\s*$",
)
TOPIC_META_RE = re.compile(
    r"^Topic\s+(\d+)\s+of\s+(\d+)\s*·\s*(.+)$",
    re.IGNORECASE,
)
OBJECTIVE_RE = re.compile(r"^\s*(\d+)\s+(.+)$")
FIGURE_RE = re.compile(r"^Figure\s+\d+\.\d+\b", re.IGNORECASE)
SELF_CHECK_Q_RE = re.compile(r"^Q(\d+)\s+(.+)$")
ORG_ROW_START = re.compile(r"^\s*(\d+)\s{2,}(.+)$")
PAGE_NUM_TAIL = re.compile(r"\s{2,}\d{2}\s*$")
STUDY_NOTES_RE = re.compile(r"S\s*T\s*U\s*D\s*Y\s*N\s*O\s*T\s*E\s*S", re.I)

SMALL_WORDS = frozenset(
    {"a", "an", "and", "as", "at", "for", "in", "of", "on", "or", "the", "to", "vs"}
)

ACRONYM_FIXES = (
    ("Cnn ", "CNN "),
    ("Cnns", "CNNs"),
    ("Rnns", "RNNs"),
    ("Vits", "ViTs"),
    ("Vaes", "VAEs"),
    ("Gans", "GANs"),
    ("Llms", "LLMs"),
    ("Rlhf", "RLHF"),
    ("Ddpm", "DDPM"),
    ("Lora", "LoRA"),
    ("Qlora", "QLoRA"),
    ("Rag", "RAG"),
    ("O Cr", "OCR"),
    ("Iot", "IoT"),
)


def collapse_spaced_letters(line: str) -> str:
    tokens = line.split()
    if len(tokens) < 5:
        return line
    single = sum(1 for t in tokens if len(t) == 1 and t.isalnum())
    if single / len(tokens) < 0.5:
        return line
    out: list[str] = []
    buf: list[str] = []

    def flush() -> None:
        if buf:
            out.append("".join(buf))
            buf.clear()

    for tok in tokens:
        if len(tok) == 1 and tok.isalnum():
            buf.append(tok)
        else:
            flush()
            out.append(tok)
    flush()
    return " ".join(out)


def fix_acronyms(text: str) -> str:
    for old, new in ACRONYM_FIXES:
        text = text.replace(old, new)
    return text


def format_heading_phrase(s: str) -> str:
    s = re.sub(r"\s+", " ", s.strip())
    if s == s.upper() and len(s) > 3:
        words = s.title().split()
        out = []
        for i, w in enumerate(words):
            if i > 0 and w.lower() in SMALL_WORDS:
                out.append(w.lower())
            else:
                out.append(w)
        s = " ".join(out)
    s = fix_acronyms(s)
    return s


def extract_cover(lines: list[str]) -> tuple[int | None, str]:
    module_num: int | None = None
    title_parts: list[str] = []
    after_banner = False

    for line in lines:
        s = line.strip()
        if not s or s.upper() == "CLASS NOTES":
            continue
        if "MODULE" in s.upper() and (
            "DEEP LEARNING" in s.upper()
            or "OPTIMIZATION" in s.upper()
            or "|" in s
        ):
            m = re.search(r"MODULE\s+(\d+)", s, re.I)
            if m:
                module_num = int(m.group(1))
                after_banner = True
            continue
        if not after_banner:
            continue
        if MODULE_HDR_RE.match(s) or (
            s.upper().startswith("MODULE") and "CONTENTS" in s.upper()
        ):
            break
        if STUDY_NOTES_RE.search(s) or ("STUDY" in s.upper() and "NOTE" in s.upper()):
            break
        if COPYRIGHT_RE.match(s):
            break
        title_parts.append(re.sub(r"\s+", " ", s))

    title = " ".join(title_parts).strip()
    title = STUDY_NOTES_RE.sub("", title).strip()
    return module_num, title


def split_columns(line: str) -> list[str]:
    return [p.strip() for p in re.split(r"\s{2,}", line.strip()) if p.strip()]


def md_cell(text: str) -> str:
    return text.replace("|", "\\|").replace("\n", " ")


def parse_org_row_tail(tail: str) -> tuple[str, str, str]:
    """Return (what it covers, lesson, serves) from the remainder of an org-table row."""
    cols = split_columns(tail)
    if len(cols) >= 3 and cols[-1].startswith("LO"):
        lesson = cols[-2]
        serves = cols[-1]
        covers = " ".join(cols[:-2])
        return covers, lesson, serves
    if len(cols) == 2:
        return cols[0], cols[1], ""
    return tail.strip(), "", ""


def collect_org_table(lines: list[str], start: int) -> tuple[list[str], int]:
    rows: list[tuple[str, str, str, str]] = []
    i = start
    current: tuple[str, str, str, str] | None = None

    while i < len(lines):
        raw = lines[i]
        stripped = raw.strip()
        if MODULE_HDR_RE.match(stripped) and "TOPIC" in stripped.upper():
            break
        if PAGE_FOOTER_RE.match(stripped):
            i += 1
            continue
        if not stripped:
            i += 1
            continue
        if "what it covers" in stripped.lower() and "topic" in stripped.lower():
            i += 1
            continue

        m = ORG_ROW_START.match(raw)
        if m:
            if current:
                rows.append(current)
            topic, tail = m.group(1), m.group(2)
            covers, lesson, serves = parse_org_row_tail(tail)
            current = (topic, covers, lesson, serves)
            i += 1
            continue

        if current and not ORG_ROW_START.match(raw):
            extra = stripped
            t, cov, les, srv = current
            current = (t, f"{cov} {extra}".strip(), les, srv)
            i += 1
            continue
        if not rows and not current:
            i += 1
            continue
        break

    if current:
        rows.append(current)

    out = [
        "",
        "| Topic | What it covers | Lesson | Serves |",
        "| --- | --- | --- | --- |",
    ]
    for topic, covers, lesson, serves in rows:
        out.append(
            f"| {md_cell(topic)} | {md_cell(covers)} | {md_cell(lesson)} | {md_cell(serves)} |"
        )
    out.append("")
    return out, i


def format_glossary(lines: list[str]) -> list[str]:
    out = ["", "| Term | Definition | Topic |", "| --- | --- | --- |"]
    term = definition = topic = ""
    for raw in lines:
        line = raw.strip()
        if not line or line.lower().startswith("term"):
            continue
        cols = split_columns(raw)
        if len(cols) >= 3 and re.match(r"^[\d,\s]+$", cols[-1]):
            if term:
                out.append(
                    f"| {md_cell(term)} | {md_cell(definition)} | {md_cell(topic)} |"
                )
            term, definition, topic = cols[0], cols[1], cols[-1]
            continue
        if len(cols) == 2 and re.match(r"^[\d,\s]+$", cols[-1]):
            if term:
                out.append(
                    f"| {md_cell(term)} | {md_cell(definition)} | {md_cell(topic)} |"
                )
            term, definition, topic = cols[0], cols[1], cols[-1]
            continue
        if term and line:
            definition = f"{definition} {line}".strip()
    if term:
        out.append(f"| {md_cell(term)} | {md_cell(definition)} | {md_cell(topic)} |")
    out.append("")
    return out


def is_diagram_line(line: str) -> bool:
    if "⊙" in line or "→Σ" in line:
        return True
    if re.match(r"^\d+\s+\d", line) and line.count(" ") >= 4:
        return True
    if re.search(r"\d+\.\s*\d+\s+\d+", line):
        return True
    upper = sum(1 for c in line if c.isupper())
    lower = sum(1 for c in line if c.islower())
    if len(line) > 35 and upper > lower * 2 and not line.endswith("."):
        return True
    return False


def is_prose_subheading(line: str, next_line: str | None) -> bool:
    if not line or len(line) > 72 or re.fullmatch(r"\d+", line):
        return False
    if line.endswith((".", "?", "!", ";", ":")):
        return False
    if line.isupper() or line.lower() == line:
        return False
    if not next_line or len(next_line) < 50:
        return False
    if next_line[0].islower():
        return False
    alpha = re.sub(r"[^a-zA-Z]", "", line)
    if len(alpha) < 8:
        return False
    return True


def format_class_notes(raw: str, module_num: int | None = None) -> str:
    lines = [ln.rstrip() for ln in raw.replace("\f", "\n").splitlines()]
    cover_num, cover_title = extract_cover(lines)
    if module_num is None:
        module_num = cover_num or 0

    heading = (
        f"# Module {module_num}: {format_heading_phrase(cover_title)}"
        if cover_title
        else f"# Module {module_num}: Class Notes"
    )

    out: list[str] = [
        heading,
        "",
        "> BITS Pilani study notes. For enrolled learners' personal study only.",
        "",
    ]

    i = 0
    n = len(lines)
    while i < n and not MODULE_HDR_RE.match(lines[i].strip()):
        if "CONTENTS" in lines[i].upper() and "MODULE" in lines[i].upper():
            break
        i += 1

    state = "body"
    in_consolidation = False
    in_objectives = False
    current_topic_title: str | None = None
    glossary_buf: list[str] = []
    awaiting_answer = False

    def flush_glossary() -> None:
        nonlocal glossary_buf, state
        if glossary_buf:
            out.extend(format_glossary(glossary_buf))
            glossary_buf = []
        state = "body"

    def emit(line: str) -> None:
        if line == "":
            if out and out[-1] != "":
                out.append("")
            return
        out.append(line)

    while i < n:
        raw = lines[i]
        i += 1
        stripped = raw.strip()

        if not stripped:
            continue

        line = collapse_spaced_letters(stripped)
        line = PAGE_FOOTER_RE.sub("", line).strip()
        if ECOM_PAGE_FOOTER_RE.match(line):
            continue
        if not line:
            continue
        if line.upper() == "CLASS NOTES":
            continue
        if COPYRIGHT_RE.match(line):
            continue
        if STUDY_NOTES_RE.search(line):
            continue
        if "|" in line and "MODULE" in line.upper() and (
            "DEEP LEARNING" in line.upper()
            or "OPTIMIZATION" in line.upper()
            or "RETAIL" in line.upper()
        ):
            continue

        m_mod = MODULE_HDR_RE.match(line)
        if m_mod:
            section = m_mod.group(2).strip().upper()
            in_objectives = False
            if section == "CONTENTS":
                flush_glossary()
                in_consolidation = False
                emit("## Contents")
                state = "contents"
                continue
            if section.startswith("MODULE OVERVIEW"):
                flush_glossary()
                in_consolidation = False
                emit("## Module overview")
                state = "body"
                continue
            if section.startswith("TOPIC"):
                flush_glossary()
                in_consolidation = False
                topic_rest = re.sub(r"^TOPIC\s+\d+\s*·\s*", "", m_mod.group(2), flags=re.I)
                topic_title = format_heading_phrase(topic_rest)
                current_topic_title = topic_title
                emit(f"## {topic_title}")
                state = "body"
                continue
            if section.startswith("CONSOLIDATION"):
                flush_glossary()
                if not in_consolidation:
                    emit("## Consolidation")
                    in_consolidation = True
                state = "body"
                continue

        if state == "glossary":
            glossary_buf.append(raw)
            continue

        lower = line.lower()
        if lower in ("glossary", "concept map", "self-check", "self-check questions"):
            in_objectives = False
            emit(f"### {format_heading_phrase(line)}")
            if lower == "glossary":
                state = "glossary"
            elif lower == "concept map":
                emit("")
                emit(
                    "*One-page concept map from the PDF — see the module deck for the full diagram.*"
                )
            continue

        if state == "contents":
            if line.upper() == "CONSOLIDATION":
                emit("")
                emit("**Consolidation**")
                continue
            m_part_toc = TOC_PART_RE.match(line)
            if m_part_toc:
                emit(f"- **Part {m_part_toc.group(1)}.** {m_part_toc.group(2).strip()}")
                continue
            m_top_toc = TOC_TOPIC_RE.match(line)
            if m_top_toc:
                emit(f"  - **{m_top_toc.group(1)}.** {m_top_toc.group(2).strip()}")
                continue
            if lower.startswith("contents"):
                continue
            line = PAGE_NUM_TAIL.sub("", line).strip()
            lower = line.lower()
            if "module overview" in lower:
                continue
            if lower in ("concept map", "glossary", "self-check questions"):
                emit(f"- {format_heading_phrase(line)}")
                continue
            if line:
                emit(line)
            continue

        m_part = PART_RE.match(line)
        if m_part:
            part_body = m_part.group(2).strip()
            if re.search(r"\bTOPIC\s+\d+\b", part_body, re.I):
                emit(f"*{format_heading_phrase(part_body)}*")
            else:
                emit(f"### Part {m_part.group(1)}: {format_heading_phrase(part_body)}")
            continue

        if re.match(r"^PART [A-Z] ·", line, re.I) and "TOPIC" in line.upper():
            sub = format_heading_phrase(re.sub(r"^PART\s+[A-Z]\s*·\s*", "", line, flags=re.I))
            emit(f"*{sub}*")
            continue

        m_meta = TOPIC_META_RE.match(line)
        if m_meta:
            emit(
                f"*Topic {m_meta.group(1)} of {m_meta.group(2)} · {m_meta.group(3).strip()}*"
            )
            continue

        if current_topic_title and line.lower() == current_topic_title.lower():
            current_topic_title = None
            continue

        if re.fullmatch(r"\d+", line):
            continue

        if lower == "learning objectives":
            in_objectives = True
            emit("### Learning objectives")
            continue

        if lower == "how the module is organised":
            in_objectives = False
            emit("### How the module is organised")
            table_lines, i = collect_org_table(lines, i)
            out.extend(table_lines)
            continue

        if lower == "module overview":
            continue

        if in_objectives:
            if line.startswith("By the end"):
                emit(line)
                continue
            mobj = OBJECTIVE_RE.match(raw)
            if mobj and int(mobj.group(1)) <= 15:
                emit(f"{mobj.group(1)}. {mobj.group(2).strip()}")
                continue
            if out and re.match(r"^\d+\.\s", out[-1]):
                out[-1] = f"{out[-1]} {line.strip()}"
                continue
            in_objectives = False

        if is_diagram_line(line):
            emit(f"> *{line.strip()}*")
            continue

        if FIGURE_RE.match(line):
            emit(f"*{line}*")
            continue

        m_q = SELF_CHECK_Q_RE.match(line)
        if m_q:
            awaiting_answer = True
            emit(f"**Q{m_q.group(1)}.** {m_q.group(2).strip()}")
            continue
        if awaiting_answer:
            if line.startswith("**Q") or m_mod:
                awaiting_answer = False
            else:
                emit(f"> {line}")
                if i < n and lines[i].strip().startswith("**Q"):
                    awaiting_answer = False
                continue

        next_line = lines[i].strip() if i < n else None
        if is_prose_subheading(line, next_line):
            emit(f"### {line}")
            continue

        if raw.lstrip().startswith("•"):
            emit(f"- {line.lstrip('•').strip()}")
            continue

        emit(line)

    flush_glossary()

    text = "\n".join(out)
    text = re.sub(r"\n{3,}", "\n\n", text)
    text = re.sub(r"(?<![\n|])(\n)(## )", r"\n\n\2", text)
    text = re.sub(r"(\n)(### )", r"\n\n\2", text)
    return text.strip() + "\n"


def main() -> None:
    import argparse
    import subprocess
    from pathlib import Path

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--from-raw",
        action="store_true",
        help="Regenerate from transcriptions/raw PDFs (default: reformat existing .md)",
    )
    args = parser.parse_args()

    base = Path("bits-pilani/trimester-4/notes/deep-learning/transcriptions")
    raw = base / "raw"

    for week in range(1, 14):
        week_dir = base / f"week-{week:02d}"
        out_path = week_dir / f"00-module-{week:02d}-class-notes.md"
        if args.from_raw:
            pdf = raw / f"Deep_Learning_Module{week}_Class_Notes.pdf"
            if not pdf.is_file():
                continue
            proc = subprocess.run(
                ["pdftotext", "-layout", str(pdf), "-"],
                capture_output=True,
                text=True,
                check=True,
            )
            body = proc.stdout
        elif out_path.is_file():
            body = out_path.read_text(encoding="utf-8")
            if body.startswith("# "):
                body = re.sub(r"^# .+\n\n", "", body, count=1)
                body = re.sub(r"^> .+\n\n", "", body, count=1)
        else:
            continue

        formatted = format_class_notes(body, module_num=week)
        out_path.write_text(formatted, encoding="utf-8")
        print(out_path)


if __name__ == "__main__":
    main()

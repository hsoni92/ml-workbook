#!/usr/bin/env python3
"""Organize Retail Management course raw PDFs into transcriptions/week-NN."""

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from arm_class_notes_md import discover_class_notes_pdf, format_arm_class_notes

RAW = Path(
    "bits-pilani/trimester-4/notes/analytics-for-retail-management/transcriptions/raw"
).resolve()
OUT_ROOT = RAW.parent
MAX_WEEK = 13

SKIP_LINE = (
    "analytics for retail management",
    "video transcript",
    "bits pilani",
    "●",
)


def slugify(name: str) -> str:
    name = name.replace("_", "-").lower()
    name = re.sub(r"[^a-z0-9-]+", "-", name)
    return re.sub(r"-+", "-", name).strip("-")[:80]


def pdf_to_text(pdf_path: Path) -> str:
    result = subprocess.run(
        ["pdftotext", "-layout", str(pdf_path), "-"],
        capture_output=True,
        text=True,
        check=True,
    )
    return result.stdout


def discover_transcript_pdf(raw: Path, week: int) -> Path | None:
    for p in sorted(raw.iterdir()):
        if not p.is_file() or not p.name.lower().endswith(".pdf"):
            continue
        if "transcript" not in p.name.lower():
            continue
        m = re.search(r"W(\d+)", p.name, re.I)
        if m and int(m.group(1)) == week:
            return p
    return None


def page_title(page: str) -> str:
    for line in page.splitlines():
        s = line.strip()
        if not s or len(s) > 72:
            continue
        lower = s.lower()
        if any(skip in lower for skip in SKIP_LINE):
            continue
        if s.endswith(".") and len(s) > 45:
            continue
        if re.match(r"^Week\s+\d+", s, re.I):
            return s
        if re.match(r"^Lesson\s+\d+", s, re.I):
            return s
        if sum(c.isalpha() for c in s) >= 8 and not s.islower():
            return s
    return ""


def split_transcript_pages(text: str) -> list[tuple[str, str]]:
    parts: list[tuple[str, str]] = []
    for idx, page in enumerate(text.split("\f"), start=1):
        page = page.strip()
        if not page:
            continue
        title = page_title(page) or f"segment-{idx}"
        parts.append((slugify(title) or f"segment-{idx}", page))
    return parts


def main() -> None:
    if not RAW.is_dir():
        raise SystemExit(f"missing raw dir: {RAW}")

    OUT_ROOT.mkdir(parents=True, exist_ok=True)

    for week in range(1, MAX_WEEK + 1):
        week_slug = f"week-{week:02d}"
        dest = OUT_ROOT / week_slug
        dest.mkdir(parents=True, exist_ok=True)

        transcript_pdf = discover_transcript_pdf(RAW, week)
        if transcript_pdf:
            pages = split_transcript_pages(pdf_to_text(transcript_pdf))
            for i, (stem, body) in enumerate(pages, start=1):
                if not stem.endswith("-transcript"):
                    stem += "-transcript"
                (dest / f"{i:02d}-{stem}.txt").write_text(body.strip() + "\n", encoding="utf-8")
            print(f"{week_slug}: {len(pages)} transcript segment(s)")

        notes_pdf = discover_class_notes_pdf(RAW, week)
        if notes_pdf:
            md = format_arm_class_notes(pdf_to_text(notes_pdf), week)
            (dest / f"00-module-{week:02d}-class-notes.md").write_text(md, encoding="utf-8")
            print(f"{week_slug}: class notes md")

    print(f"Done -> {OUT_ROOT}")


if __name__ == "__main__":
    main()

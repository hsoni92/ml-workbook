#!/usr/bin/env python3
"""Format Analytics for E-Commerce class-note PDFs (BITS layouts)."""

from __future__ import annotations

import re

from dl_class_notes_md import (
    collapse_spaced_letters,
    format_class_notes,
    format_heading_phrase,
    COPYRIGHT_RE,
)

ECOM_PAGE_FOOTER_RE = re.compile(
    r"^Analytics for E-Commerce\s*\|.*CLASS NOTES.*$",
    re.I,
)
ECOM_CLASS_HDR_RE = re.compile(
    r"^ECOM\s*·\s*MODULE\s*(\d+)\s*·\s*CLASS NOTES$",
    re.I,
)
def week_num_from_banner(line: str) -> int | None:
    collapsed = collapse_spaced_letters(line.strip()).upper()
    if "COMMERCE" not in collapsed and "ANALYTICS" not in collapsed.replace(" ", ""):
        return None
    m = re.search(r"WEEK\s*(\d+)", collapsed, re.I)
    return int(m.group(1)) if m else None


def extract_cover_ecom(lines: list[str]) -> tuple[int | None, str]:
    module_num: int | None = None
    title_parts: list[str] = []
    after_module_line = False
    week_edition = False
    after_week_banner = False

    for line in lines:
        s = line.strip()
        if not s or "TERM4" in s or re.match(r"^CLAS\s*S", s, re.I):
            continue
        collapsed = collapse_spaced_letters(s)
        banner_week = week_num_from_banner(s)
        if banner_week is not None:
            week_edition = True
            after_week_banner = True
            module_num = banner_week
            continue
        if "ANALYTICS FOR E-COMMERCE" in s.upper() and not week_edition:
            continue
        m_mod = re.match(r"^Module\s+(\d+)\s*$", s, re.I)
        if m_mod:
            module_num = int(m_mod.group(1))
            after_module_line = True
            continue
        if week_edition and after_week_banner:
            if ECOM_PAGE_FOOTER_RE.match(s) or COPYRIGHT_RE.match(s):
                break
            if "CLASS NOTES" in collapsed.upper():
                break
            if re.match(r"^WEEK\s*\d+", collapsed, re.I):
                break
            if len(s) > 2 and not s.startswith("©"):
                title_parts.append(re.sub(r"\s+", " ", s))
            continue
        if not after_module_line:
            continue
        if ECOM_CLASS_HDR_RE.match(collapsed):
            break
        if "INSTRUCTOR" in s.upper() or ECOM_PAGE_FOOTER_RE.match(s):
            break
        if COPYRIGHT_RE.match(s):
            break
        if s.upper() == "CONTENTS":
            break
        if re.match(r"^\d+(\.\d+)?\s", s):
            break
        title_parts.append(re.sub(r"\s+", " ", s))

    title = " ".join(title_parts).strip()
    title = re.sub(r"\s*&\s*", " & ", title)
    title = re.sub(r"\s+C\s+L\s+AS\s+S.*$", "", title, flags=re.I).strip()
    title = collapse_spaced_letters(title) if "S N O T E S" in title else title
    return module_num, title


def preprocess_ecom_class_notes(raw: str, week: int) -> str:
    week_style = any(
        week_num_from_banner(ln) is not None
        for ln in raw.splitlines()[:40]
    )

    out: list[str] = []
    inserted_contents = False

    for ln in raw.splitlines():
        s = ln.rstrip()
        if ECOM_PAGE_FOOTER_RE.match(s.strip()):
            continue
        collapsed = collapse_spaced_letters(s.strip())

        m = ECOM_CLASS_HDR_RE.match(collapsed)
        if m:
            out.append(f"MODULE {m.group(1)} · CONTENTS")
            inserted_contents = True
            continue

        if week_style:
            wm = re.match(r"^WEEK\s*(\d+)\s*·\s*(.+)$", collapsed, re.I)
            if wm:
                rest = wm.group(2).strip()
                if rest.upper() in ("FRONT MATTER", "CLASS NOTES"):
                    continue
                if "TOPIC" in rest.upper():
                    out.append(
                        re.sub(
                            r"^WEEK\s*\d+\s*·",
                            f"MODULE {week} ·",
                            collapsed,
                            flags=re.I,
                        )
                    )
                    continue
            if not inserted_contents and re.match(
                r"^Topic Map\s*$", s.strip(), re.I
            ):
                out.append(f"MODULE {week} · CONTENTS")
                inserted_contents = True

        if not inserted_contents and s.strip().lower() == "contents":
            out.append(f"MODULE {week} · CONTENTS")
            inserted_contents = True

        out.append(s)

    if week_style and not inserted_contents:
        out.insert(0, f"MODULE {week} · CONTENTS")
        out.insert(1, "")

    return "\n".join(out)


def format_ecom_class_notes(raw: str, module_num: int) -> str:
    pre = preprocess_ecom_class_notes(raw, module_num)
    cover_num, cover_title = extract_cover_ecom(pre.splitlines())
    week = module_num or cover_num or 0
    body = format_class_notes(pre, module_num=week)

    if cover_title:
        title = format_heading_phrase(cover_title)
        body = re.sub(
            r"^# Module \d+: .+\n",
            f"# Module {week}: {title}\n",
            body,
            count=1,
        )
    return body


def discover_class_notes_pdf(raw: Path, week: int) -> Path | None:
    from pathlib import Path as P

    raw = P(raw)
    patterns = [
        f"ECOM_Week{week}_Class_Notes_Updated.pdf",
        f"ECOM_Week{week}_Class_Notes.pdf",
        f"Ecommerce Week {week} Class notes.pdf",
        f"Ecom Week {week} Class Notes.pdf",
    ]
    for name in patterns:
        p = raw / name
        if p.is_file():
            return p
    return None


def main() -> None:
    import subprocess
    from pathlib import Path

    raw = Path(
        "bits-pilani/trimester-4/notes/analytics-for-e-commerce/transcriptions/raw"
    )
    out_root = raw.parent
    for week in range(1, 14):
        notes = discover_class_notes_pdf(raw, week)
        if not notes:
            continue
        text = subprocess.run(
            ["pdftotext", "-layout", str(notes), "-"],
            capture_output=True,
            text=True,
            check=True,
        ).stdout
        dest = out_root / f"week-{week:02d}" / f"00-module-{week:02d}-class-notes.md"
        dest.write_text(format_ecom_class_notes(text, week), encoding="utf-8")
        print(dest, dest.read_text().count("\n"))


if __name__ == "__main__":
    main()

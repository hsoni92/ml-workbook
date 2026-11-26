#!/usr/bin/env python3
"""Download Lumen lecture MP4s and VTTs; export plain-text transcripts.

Reads lectures_manifest.json in the course folder (see examples/ in this skill).
Requires .session_cookie in the same folder (from Browser MCP; delete after use).
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import quote, unquote, urljoin

DEFAULT_HOST = "https://lumen.bitspilani-digital.edu.in"


def load_cookie(base: Path) -> str:
    path = base / ".session_cookie"
    if not path.is_file():
        print(f"Missing {path}", file=sys.stderr)
        sys.exit(1)
    return path.read_text().strip()


def curl_cmd(cookie: str) -> list[str]:
    return [
        "curl",
        "-fsSL",
        "--compressed",
        "-H",
        f"Cookie: {cookie.strip()}",
        "-H",
        "User-Agent: Mozilla/5.0 (X11; Linux x86_64) Chrome/157",
    ]


def curl_fetch(url: str, cookie: str, *, out: Path | None = None, timeout: int = 600) -> bytes:
    cmd = curl_cmd(cookie)
    if out is not None:
        cmd.extend(["-o", str(out), url])
    else:
        cmd.append(url)
    return subprocess.check_output(cmd, timeout=timeout)


def enforced_prefix(cfg: dict) -> str:
    path = cfg["enforced_path"].strip("/")
    host = cfg.get("host", DEFAULT_HOST).rstrip("/")
    return f"{host}/content/enforced/{path}/"


def html_recording_url(cfg: dict, page_name: str) -> str:
    ou = cfg["ou"]
    enc = quote(page_name, safe="")
    return f"{enforced_prefix(cfg)}{enc}?ou={ou}&d2l_body_type=3"


def vtt_url(cfg: dict, entry: dict) -> str:
    if "url" in entry:
        return entry["url"]
    ou = cfg["ou"]
    enc = quote(entry["vtt_filename"], safe="")
    return f"{enforced_prefix(cfg)}{enc}?ou={ou}"


def extract_mp4(html: str, prefix: str) -> str | None:
    m = re.search(r'(?:src|href)="([^"]+\.mp4[^"]*)"', html, re.I)
    if m:
        return m.group(1).replace("&amp;", "&")
    m = re.search(r"([^\"'\\s>]+\.mp4)", html, re.I)
    if m:
        fn = m.group(1)
        if not fn.startswith("http"):
            return urljoin(prefix, fn)
        return fn
    return None


def normalize_mp4_url(mp4_ref: str, cfg: dict, prefix: str) -> str:
    host = cfg.get("host", DEFAULT_HOST).rstrip("/")
    if mp4_ref.startswith("/"):
        mp4_url = f"{host}{mp4_ref}"
    elif not mp4_ref.startswith("http"):
        mp4_url = urljoin(prefix, mp4_ref)
    else:
        mp4_url = mp4_ref
    ou = cfg["ou"]
    if "ou=" not in mp4_url:
        sep = "&" if "?" in mp4_url else "?"
        mp4_url = f"{mp4_url}{sep}ou={ou}"
    return mp4_url


def looks_like_login_html(path: Path) -> bool:
    head = path.read_bytes()[:512]
    text = head.decode("utf-8", errors="replace").lower()
    return text.startswith("<!") and "login" in text


def valid_video(path: Path) -> bool:
    if not path.is_file() or path.stat().st_size < 1_000_000:
        return False
    h = path.read_bytes()[:8]
    return not h.startswith(b"<!")


def download_videos(base: Path, cfg: dict, cookie: str) -> list[dict]:
    prefix = enforced_prefix(cfg)
    resolved: list[dict] = []

    for entry in cfg.get("recordings", []):
        week = entry["week_folder"]
        page = entry["recording_html"]
        dest_name = entry.get("video_filename", "01-lecture-recording.mp4")
        dest = base / week / dest_name
        page_url = html_recording_url(cfg, page)

        try:
            html = curl_fetch(page_url, cookie).decode("utf-8", errors="replace")
        except subprocess.CalledProcessError as e:
            print(f"FAIL HTML {page}: {e}", file=sys.stderr)
            continue

        if "login" in html[:2500].lower() and "<!DOCTYPE" in html[:200]:
            print(f"FAIL {page}: login HTML (refresh cookie)", file=sys.stderr)
            continue

        mp4_ref = extract_mp4(html, prefix)
        if not mp4_ref:
            print(f"FAIL {page}: no mp4 embedded", file=sys.stderr)
            continue

        mp4_url = normalize_mp4_url(mp4_ref, cfg, prefix)
        resolved.append(
            {
                "week_folder": week,
                "recording_html": page,
                "mp4_url": mp4_url,
                "dest": str(dest),
            }
        )

        if valid_video(dest):
            print(f"skip {dest} ({dest.stat().st_size:,} bytes)")
            continue

        dest.parent.mkdir(parents=True, exist_ok=True)
        print(f"GET {dest_name} -> {dest}")
        try:
            curl_fetch(mp4_url, cookie, out=dest, timeout=3600)
        except subprocess.CalledProcessError as e:
            print(f"FAIL mp4 {dest_name}: {e}", file=sys.stderr)
            dest.unlink(missing_ok=True)
            continue

        if looks_like_login_html(dest) or not valid_video(dest):
            size = dest.stat().st_size if dest.is_file() else 0
            dest.unlink(missing_ok=True)
            print(f"FAIL {dest_name}: not a video ({size} bytes)", file=sys.stderr)
            continue
        print(f"OK {dest} ({dest.stat().st_size:,} bytes)")

    out = base / "videos_manifest.json"
    out.write_text(json.dumps(resolved, indent=2))
    print(f"Wrote {out} ({len(resolved)} entries)")
    return resolved


def download_vtts(base: Path, cfg: dict, cookie: str) -> None:
    vtt_dir = base / "VTT"
    for entry in cfg.get("transcripts", []):
        url = vtt_url(cfg, entry)
        name = entry.get("vtt_basename") or unquote(url.split("/")[-1].split("?")[0])
        dest = vtt_dir / entry.get("notes_week_folder", "misc") / name
        if dest.is_file() and dest.read_bytes()[:8].startswith(b"WEBVTT"):
            print(f"skip {dest}")
            continue
        dest.parent.mkdir(parents=True, exist_ok=True)
        print(f"GET {name}")
        try:
            curl_fetch(url, cookie, out=dest, timeout=300)
        except subprocess.CalledProcessError as e:
            print(f"FAIL {name}: {e}", file=sys.stderr)
            continue
        if not dest.read_bytes()[:8].startswith(b"WEBVTT"):
            preview = dest.read_text(errors="replace")[:80]
            dest.unlink(missing_ok=True)
            print(f"FAIL {name}: expected WEBVTT, got {preview!r}", file=sys.stderr)
            continue
        print(f"OK {dest}")


def vtt_to_plaintext(content: str, *, strip_speakers: bool = True) -> str:
    lines: list[str] = []
    for raw in content.splitlines():
        s = raw.strip()
        if not s or s == "WEBVTT" or s.startswith("NOTE"):
            continue
        if re.match(r"\d{2}:\d{2}:\d{2}\.\d{3}", s) or re.fullmatch(r"\d+", s):
            continue
        if "-->" in s:
            continue
        if strip_speakers and ": " in s:
            prefix, rest = s.split(": ", 1)
            if len(prefix) < 48 and not prefix.startswith("http"):
                s = rest.strip()
        lines.append(s)
    return "\n".join(lines) + ("\n" if lines else "")


def export_plaintext(base: Path, cfg: dict) -> None:
    notes_root = cfg.get("notes_transcriptions_dir")
    if not notes_root:
        print("notes_transcriptions_dir not set; skip export", file=sys.stderr)
        return
    notes_path = Path(notes_root).expanduser().resolve()
    vtt_dir = base / "VTT"

    for entry in cfg.get("transcripts", []):
        week = entry["notes_week_folder"]
        txt_name = entry.get("txt_filename", "01-lecture-recording-transcript.txt")
        url = vtt_url(cfg, entry)
        name = entry.get("vtt_basename") or unquote(url.split("/")[-1].split("?")[0])
        src = vtt_dir / week / name
        if not src.is_file():
            alt = list((vtt_dir / week).glob("*.vtt")) if (vtt_dir / week).is_dir() else []
            if len(alt) == 1:
                src = alt[0]
            else:
                print(f"FAIL export {week}: missing {src}", file=sys.stderr)
                continue
        dest = notes_path / week / txt_name
        dest.parent.mkdir(parents=True, exist_ok=True)
        body = src.read_text(encoding="utf-8", errors="replace")
        dest.write_text(vtt_to_plaintext(body))
        print(f"OK {dest} ({dest.stat().st_size:,} bytes)")


def notes_week_from_recording(entry: dict) -> str:
    if "notes_week_folder" in entry:
        return entry["notes_week_folder"]
    week = entry.get("week_folder", "week_01")
    return week.lower().replace("_", "-")


def transcribe_from_manifest(
    base: Path,
    cfg: dict,
    *,
    model: str,
    device: str,
    language: str | None,
    force: bool,
) -> None:
    scripts = Path(__file__).resolve().parent
    if str(scripts) not in sys.path:
        sys.path.insert(0, str(scripts))
    from transcribe_video import transcribe_media

    notes_root = cfg.get("notes_transcriptions_dir")
    if not notes_root:
        print("Set notes_transcriptions_dir in lectures_manifest.json", file=sys.stderr)
        sys.exit(1)
    notes_path = Path(notes_root).expanduser().resolve()

    for entry in cfg.get("recordings", []):
        video_name = entry.get("video_filename", "01-lecture-recording.mp4")
        video = base / entry["week_folder"] / video_name
        if not video.is_file():
            print(f"FAIL {entry['week_folder']}: missing {video}", file=sys.stderr)
            continue
        week = notes_week_from_recording(entry)
        txt_name = entry.get("txt_filename", "01-lecture-recording-transcript.txt")
        dest = notes_path / week / txt_name
        if dest.is_file() and not force and dest.stat().st_size > 500:
            print(f"skip {dest}")
            continue
        print(f"Whisper {video.name} -> {dest}")
        dest.parent.mkdir(parents=True, exist_ok=True)
        text = transcribe_media(
            video,
            model=model,
            device=device,
            language=language,
        )
        dest.write_text(text, encoding="utf-8")
        print(f"OK {dest} ({dest.stat().st_size:,} bytes)")


def load_config(base: Path) -> dict:
    manifest = base / "lectures_manifest.json"
    if not manifest.is_file():
        print(f"Missing {manifest}", file=sys.stderr)
        sys.exit(1)
    return json.loads(manifest.read_text())


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--dir",
        type=Path,
        required=True,
        help="Course folder with lectures_manifest.json and .session_cookie",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("videos", help="Download lecture MP4s into Week_XX/")
    sub.add_parser("vtt", help="Download official VTT files into VTT/week-XX/")
    sub.add_parser("export-txt", help="Convert downloaded VTT to notes transcriptions/")
    sub.add_parser("all", help="videos, then vtt, then export-txt")

    p_tw = sub.add_parser(
        "transcribe-whisper",
        help="Local faster-whisper transcription from downloaded MP4s",
    )
    p_tw.add_argument("--model", default="small")
    p_tw.add_argument("--device", choices=("auto", "cpu", "cuda"), default="auto")
    p_tw.add_argument(
        "--language",
        default="en",
        help="Language code or 'auto'",
    )
    p_tw.add_argument("--force", action="store_true", help="Overwrite existing .txt")

    args = parser.parse_args()
    base = args.dir.expanduser().resolve()
    cfg = load_config(base)
    cookie = None

    if args.command in ("videos", "vtt", "all"):
        cookie = load_cookie(base)

    if args.command in ("videos", "all"):
        download_videos(base, cfg, cookie)
    if args.command in ("vtt", "all"):
        download_vtts(base, cfg, cookie)
    if args.command in ("export-txt", "all"):
        export_plaintext(base, cfg)

    if args.command == "transcribe-whisper":
        lang = None if args.language == "auto" else args.language
        transcribe_from_manifest(
            base,
            cfg,
            model=args.model,
            device=args.device,
            language=lang,
            force=args.force,
        )

    if args.command == "all":
        print("Done. Delete .session_cookie when finished.")


if __name__ == "__main__":
    main()

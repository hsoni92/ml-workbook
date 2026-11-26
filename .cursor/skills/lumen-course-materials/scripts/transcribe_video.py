#!/usr/bin/env python3
"""Local speech-to-text for lecture MP4/MP3 using faster-whisper and ffmpeg.

Install once:

  pip install -r .cursor/skills/lumen-course-materials/scripts/requirements-transcribe.txt

Example:

  python3 transcribe_video.py lecture.mp4 -o transcript.txt
  python3 transcribe_video.py lecture.mp4 --model small --device cuda
"""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
import tempfile
from pathlib import Path

AUDIO_EXTS = {".mp3", ".wav", ".m4a", ".flac", ".ogg", ".aac"}
VIDEO_EXTS = {".mp4", ".mkv", ".webm", ".mov", ".avi"}


def require_ffmpeg() -> None:
    if subprocess.run(["which", "ffmpeg"], capture_output=True).returncode != 0:
        print("ffmpeg not found (install with your package manager)", file=sys.stderr)
        sys.exit(1)


def require_whisper() -> None:
    try:
        import faster_whisper  # noqa: F401
    except ImportError:
        print(
            "faster-whisper not installed. Run:\n"
            "  pip install -r .cursor/skills/lumen-course-materials/scripts/requirements-transcribe.txt",
            file=sys.stderr,
        )
        sys.exit(1)


def extract_audio_16k_mono(media: Path, wav: Path) -> None:
    cmd = [
        "ffmpeg",
        "-y",
        "-i",
        str(media),
        "-vn",
        "-ac",
        "1",
        "-ar",
        "16000",
        "-c:a",
        "pcm_s16le",
        str(wav),
    ]
    subprocess.run(cmd, check=True, capture_output=True)


def resolve_device(device: str) -> tuple[str, str]:
    """Return (device, compute_type) for WhisperModel."""
    if device == "cpu":
        return "cpu", "int8"
    if device == "cuda":
        return "cuda", "int8_float16"

    try:
        import ctranslate2

        if ctranslate2.get_cuda_device_count() > 0:
            return "cuda", "int8_float16"
    except Exception:
        pass
    return "cpu", "int8"


def media_to_wav(media: Path) -> tuple[Path, tempfile.TemporaryDirectory | None]:
    suf = media.suffix.lower()
    if suf == ".wav":
        return media, None
    if suf in AUDIO_EXTS or suf in VIDEO_EXTS:
        tmp = tempfile.TemporaryDirectory(prefix="lumen-wav-")
        wav = Path(tmp.name) / "audio.wav"
        extract_audio_16k_mono(media, wav)
        return wav, tmp
    print(f"Unsupported file type: {media.suffix}", file=sys.stderr)
    sys.exit(1)


def transcribe_media(
    media: Path,
    *,
    model: str = "small",
    device: str = "auto",
    language: str | None = "en",
    task: str = "transcribe",
) -> str:
    """Return plain text: one trimmed segment per line (matches course note style)."""
    require_ffmpeg()
    require_whisper()
    from faster_whisper import WhisperModel

    wav_path, tmp = media_to_wav(media.resolve())
    dev, compute_type = resolve_device(device)
    print(f"Model {model} on {dev} ({compute_type})", file=sys.stderr)

    whisper = WhisperModel(model, device=dev, compute_type=compute_type)
    segments, info = whisper.transcribe(
        str(wav_path),
        language=language,
        task=task,
        beam_size=5,
        vad_filter=True,
        condition_on_previous_text=True,
    )
    print(f"Detected language: {info.language} ({info.language_probability:.0%})", file=sys.stderr)

    lines: list[str] = []
    for seg in segments:
        text = seg.text.strip()
        text = re.sub(r"\s+", " ", text)
        if text:
            lines.append(text)
            print(f"  [{seg.start:7.1f}s] {text[:80]}{'…' if len(text) > 80 else ''}", file=sys.stderr)

    if tmp is not None:
        tmp.cleanup()

    return "\n".join(lines) + ("\n" if lines else "")


def default_output_path(media: Path) -> Path:
    return media.with_name(media.stem + "-transcript.txt")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("media", type=Path, nargs="+", help="Video or audio file(s)")
    parser.add_argument(
        "-o",
        "--output",
        type=Path,
        help="Output .txt (only valid with a single input file)",
    )
    parser.add_argument(
        "--model",
        default="small",
        help="Whisper model: tiny, base, small, medium, large-v3 (default: small)",
    )
    parser.add_argument(
        "--device",
        choices=("auto", "cpu", "cuda"),
        default="auto",
        help="Inference device (default: auto)",
    )
    parser.add_argument(
        "--language",
        default="en",
        help="Language code, or 'auto' to detect (default: en)",
    )
    parser.add_argument(
        "--task",
        choices=("transcribe", "translate"),
        default="transcribe",
        help="transcribe (same language) or translate to English",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Overwrite existing output files",
    )
    args = parser.parse_args()

    if len(args.media) > 1 and args.output:
        print("--output only allowed with one input file", file=sys.stderr)
        sys.exit(1)

    lang = None if args.language == "auto" else args.language

    for i, media in enumerate(args.media):
        if not media.is_file():
            print(f"Missing file: {media}", file=sys.stderr)
            sys.exit(1)
        out = args.output if args.output and len(args.media) == 1 else default_output_path(media)
        if out.is_file() and not args.force and out.stat().st_size > 100:
            print(f"skip {out} (use --force)", file=sys.stderr)
            continue
        print(f"Transcribing {media} -> {out}", file=sys.stderr)
        text = transcribe_media(
            media,
            model=args.model,
            device=args.device,
            language=lang,
            task=args.task,
        )
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text, encoding="utf-8")
        print(f"OK {out} ({out.stat().st_size:,} bytes, {text.count(chr(10))} lines)")


if __name__ == "__main__":
    main()

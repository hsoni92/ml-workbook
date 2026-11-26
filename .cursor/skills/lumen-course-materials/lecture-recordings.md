# Lumen lecture recordings (MP4 + transcripts)

Use this alongside [SKILL.md](SKILL.md) when the user wants **weekly lecture videos** and **plain-text transcripts** (not only slide decks).

## Output layout

**Videos (large files):**

```text
~/Downloads/<Course_Slug>_Lumen/
  lectures_manifest.json
  .session_cookie          # temporary; never commit
  Week_01/01-lecture-recording.mp4
  Week_05/02-makeup-lecture-recording.mp4
  VTT/week-09/<name>.vtt
  videos_manifest.json     # written after video download (resolved MP4 URLs)
```

**Notes (optional):**

```text
bits-pilani/.../notes/<course>/transcriptions/
  week-09/01-lecture-recording-transcript.txt
```

Video folders use `Week_01` (downloads). Transcription folders use `week-01` (notes convention).

## One-time setup per course

### 1. Browser MCP (logged-in Lumen)

```text
browser use "<Chrome profile with BITS login>"
goto https://lumen.bitspilani-digital.edu.in/d2l/le/lessons/<ou>
wait 5000
get title
find "Week" --max all
```

For each week unit, open the unit and collect recording topics:

```text
goto .../units/<unitId>
wait 2000
find "Lecture Recording" --max all
find "Makeup" --max all
```

Per **recording** topic:

```text
goto .../topics/<topicId>
wait 4000
requests --filter "enforced"
```

Note the `Week N Lecture Recording.html` (or `Makeup Lecture Recording.html`) filename.

Per **transcript** topic:

```text
find ".vtt" --max all
```

Copy the **full enforced URL** from the link (or open VTT → `requests --filter vtt`).

Discover `enforced_path` once from any enforced URL, e.g. `7204-T1-26_MDSDF412` from:

`/content/enforced/7204-T1-26_MDSDF412/...`

### 2. Write `lectures_manifest.json`

Copy [examples/optimization-methods.lectures_manifest.json](examples/optimization-methods.lectures_manifest.json) and edit:

| Field | Meaning |
|-------|---------|
| `ou` | Course org unit from URL |
| `enforced_path` | `<ou>-T1-26_<COURSE_CODE>` |
| `notes_transcriptions_dir` | Optional path under ml-workbook for `.txt` export |
| `recordings[]` | `week_folder`, `recording_html`, `video_filename` |
| `transcripts[]` | `notes_week_folder`, `url` (full VTT URL), `txt_filename` |

Lumen often names MP4s `Optimization Methods for Analytics.mp4`, `...1.mp4`, etc. The script resolves the real URL from each recording HTML page (do not guess MP4 filenames).

### 3. Session cookie

After loading any enforced file in the browser:

```text
requests --filter enforced
request <id>
```

Copy the `cookie:` header value (no `Cookie:` prefix) into:

```text
~/Downloads/<Course_Slug>_Lumen/.session_cookie
```

Never commit this file or paste cookies in chat.

## Run the automation

From **ml-workbook** root:

```bash
mkdir -p ~/Downloads/<Course_Slug>_Lumen
cp .cursor/skills/lumen-course-materials/examples/<course>.lectures_manifest.json \
   ~/Downloads/<Course_Slug>_Lumen/lectures_manifest.json
# edit manifest + add .session_cookie

python3 .cursor/skills/lumen-course-materials/scripts/lumen_lectures.py \
  --dir ~/Downloads/<Course_Slug>_Lumen all
```

Subcommands:

| Command | Action |
|---------|--------|
| `videos` | MP4s into `Week_XX/` |
| `vtt` | Official VTT into `VTT/week-XX/` |
| `export-txt` | VTT → plain text under `notes_transcriptions_dir` |
| `transcribe-whisper` | MP4 → text locally (faster-whisper; see below) |
| `all` | videos + vtt + export-txt (not whisper) |

Delete `.session_cookie` when finished.

**Validation:** MP4 files must not start with `<!`. VTT must start with `WEBVTT`. Compare `videos_manifest.json` across weeks if a download looks like the wrong lecture (known Lumen mislinks).

## Local transcription (recommended when VTT is missing)

No browser upload. Uses **ffmpeg** + **[faster-whisper](https://github.com/SYSTRAN/faster-whisper)** on your machine.

**One-time install** (from ml-workbook root):

```bash
pip install -r .cursor/skills/lumen-course-materials/scripts/requirements-transcribe.txt
```

Single file:

```bash
python3 .cursor/skills/lumen-course-materials/scripts/transcribe_video.py \
  ~/Downloads/<Course>_Lumen/Week_09/01-lecture-recording.mp4 \
  -o bits-pilani/.../transcriptions/week-09/01-lecture-recording-transcript.txt \
  --model small --device cuda
```

Batch from manifest (after `videos` download):

```bash
python3 .cursor/skills/lumen-course-materials/scripts/lumen_lectures.py \
  --dir ~/Downloads/<Course>_Lumen transcribe-whisper --model small --device auto
```

Writes under `notes_transcriptions_dir` using each recording’s `week_folder` (`Week_01` → `week-01`) unless `notes_week_folder` / `txt_filename` are set on that recording entry.

| Model | Speed vs quality | Notes |
|-------|------------------|-------|
| `tiny` / `base` | Fast, rougher | Long CPU runs |
| `small` | **Default** | Good balance on GTX 1050-class GPUs |
| `medium` | Slower, better | If VRAM allows |

First run downloads model weights (~hundreds of MB). Expect ~real-time to 2× realtime on GPU for `small`.

**Transcript source priority:**

1. Lumen **VTT** (`vtt` + `export-txt`) when available — official, often has speaker labels.
2. **`transcribe-whisper`** when VTT is missing or wrong.
3. Skip [freeaudiototext.com](https://freeaudiototext.com/) for long lectures (20 MB free cap, unreliable on chunks).

## Agent checklist

```text
- [ ] Chrome profile with Lumen SSO (browser list / browser use)
- [ ] Build lectures_manifest.json for the course
- [ ] .session_cookie in course download dir
- [ ] lumen_lectures.py all
- [ ] Remove .session_cookie
- [ ] Report table: week × video × vtt × txt; note missing weeks / bad Lumen links
```

## Re-run for another subject

1. New Lumen `ou` URL from the user.
2. New `~/Downloads/<New_Course_Slug>_Lumen/` directory.
3. New manifest (recordings + transcript URLs).
4. Same script invocation.

Deck PDFs / Desktop layout remain on [SKILL.md](SKILL.md) (`manifest.json` + `download_materials.py`).

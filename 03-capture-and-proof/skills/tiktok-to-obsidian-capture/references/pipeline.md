# TikTok To Vault Pipeline

How `scripts/tiktok_to_notes.py` turns a TikTok link into a linked Obsidian note.

## The Four Steps

1. **Capture the link.** `yt-dlp` downloads `bestaudio` as MP3 and writes a
   metadata JSON (title, uploader, description, URL, duration). No TikTok API
   key is required.
2. **Transcribe.** Whisper turns the audio into text. Two backends:
   - `faster-whisper` (default) runs locally. Free, private, good on a VPS.
   - `openai` calls the OpenAI Whisper API (needs `OPENAI_API_KEY`).
3. **Crosslink + assemble.** The transcript is broken into readable paragraphs.
   Every existing vault note title that appears in the text is wrapped as a
   `[[wikilink]]`, longest titles first so multi-word notes win over substrings,
   and never nested inside an existing link.
4. **File it.** The note is written to the vault inbox (`01-Inbox` by default)
   with source frontmatter so the curator agent can pick it up.

## Setup

```bash
# Python dependencies
pip install -r requirements.txt

# System dependency (yt-dlp needs it to extract audio)
#   macOS:   brew install ffmpeg
#   Debian:  sudo apt install ffmpeg
```

The first local transcription downloads the Whisper model weights once
(`base` is ~140 MB). Larger models are more accurate and slower.

## Usage

```bash
# Single link, local transcription
python tiktok_to_notes.py "https://www.tiktok.com/@user/video/123" \
    --vault ~/ObsidianVault

# Several links from a file (one URL per line, # for comments)
python tiktok_to_notes.py --url-file links.txt --vault ~/ObsidianVault

# Use the OpenAI API and a bigger local model is not mixed; pick one backend
python tiktok_to_notes.py URL --vault ~/ObsidianVault --transcriber openai

# More accurate local model, drop into a different inbox folder
python tiktok_to_notes.py URL --vault ~/ObsidianVault \
    --model small --inbox 01-Inbox
```

## Flags

| Flag | Default | Purpose |
| --- | --- | --- |
| `urls` | - | One or more TikTok URLs (positional) |
| `--url-file` | - | Text file with one URL per line |
| `--vault` | required | Obsidian vault root |
| `--inbox` | `01-Inbox` | Folder inside the vault to drop notes |
| `--transcriber` | `faster-whisper` | `faster-whisper` (local) or `openai` (API) |
| `--model` | `base` | faster-whisper size: tiny/base/small/medium/large-v3 |
| `--openai-model` | `whisper-1` | OpenAI transcription model name |

## Crosslink Logic

- The vault is scanned for `*.md` files; each filename stem is a candidate title.
- `_templates/` files and `README.md` files are ignored.
- Matching is whole-word and case-insensitive, but the wikilink preserves the
  vault's canonical capitalization (the real filename).
- Each title is linked at most once per note to avoid clutter.
- Matches are **suggestions**. The note's Follow-Ups ask you to confirm them, so
  false positives (a common word that happens to be a note title) are easy to
  catch before the note leaves the inbox.

## Where The LLM Fits

The script deliberately does not write the Summary or Key Points. That keeps the
transcript honest and leaves the judgement calls to the agent (or you):

- Run the script to get the transcript and structural links into the vault fast.
- Then let Hermes / the vault curator read the transcript and fill Summary, Key
  Points, and any non-obvious links it can justify from the content.

This split means the mechanical, repeatable work is automated and the
interpretation stays grounded in the actual transcript.

## Limits And Honesty

- A clip with no speech yields an empty transcript; the note is flagged for
  review rather than padded with guesses.
- TikTok occasionally changes its site; if `yt-dlp` fails, upgrade it
  (`pip install -U yt-dlp`) before assuming the link is dead.
- Private or removed videos cannot be captured; the tool reports and skips them.

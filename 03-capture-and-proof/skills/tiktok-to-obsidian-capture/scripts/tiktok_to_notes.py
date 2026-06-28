#!/usr/bin/env python3
"""Capture a TikTok link, transcribe it, and write an Obsidian note.

Pipeline:
    TikTok URL -> yt-dlp (audio + metadata) -> Whisper (transcript)
               -> Obsidian note (frontmatter + transcript + summary)
               -> auto-crosslink against existing vault titles -> write to vault

The note is born linked: any existing vault note whose title appears in the
transcript is wrapped as a [[wikilink]], and a Source block records the URL and
author so the capture stays traceable for an LLM wiki.

Transcription backends (pick one with --transcriber):
    faster-whisper   local, free, private  (default)
    openai           OpenAI Whisper API    (needs OPENAI_API_KEY)

External dependency: the yt-dlp CLI must be on PATH (pip install yt-dlp).
ffmpeg is required by yt-dlp for audio extraction.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path


# --------------------------------------------------------------------------- #
# Step 1: capture the link (download audio + metadata via yt-dlp)
# --------------------------------------------------------------------------- #
def download_audio(url: str, workdir: Path) -> tuple[Path, dict]:
    """Download bestaudio and return (audio_path, metadata dict)."""
    out_template = str(workdir / "%(id)s.%(ext)s")
    cmd = [
        "yt-dlp",
        "--no-playlist",
        "--extract-audio",
        "--audio-format", "mp3",
        "--write-info-json",
        "--output", out_template,
        url,
    ]
    try:
        subprocess.run(cmd, check=True, capture_output=True, text=True)
    except FileNotFoundError:
        sys.exit("error: yt-dlp not found on PATH. Install with: pip install yt-dlp")
    except subprocess.CalledProcessError as exc:
        sys.exit(f"error: yt-dlp failed for {url}\n{exc.stderr}")

    info_files = list(workdir.glob("*.info.json"))
    if not info_files:
        sys.exit("error: yt-dlp produced no metadata; the link may be private or removed")
    metadata = json.loads(info_files[0].read_text(encoding="utf-8"))

    audio_files = [p for p in workdir.glob("*.mp3")]
    if not audio_files:
        sys.exit("error: no audio extracted (is ffmpeg installed?)")
    return audio_files[0], metadata


# --------------------------------------------------------------------------- #
# Step 2: transcribe
# --------------------------------------------------------------------------- #
def transcribe_local(audio_path: Path, model_size: str) -> str:
    """Transcribe with faster-whisper running locally."""
    try:
        from faster_whisper import WhisperModel
    except ImportError:
        sys.exit("error: faster-whisper not installed. Run: pip install faster-whisper")

    model = WhisperModel(model_size, device="auto", compute_type="auto")
    segments, _ = model.transcribe(str(audio_path), vad_filter=True)
    return " ".join(seg.text.strip() for seg in segments).strip()


def transcribe_openai(audio_path: Path, model_name: str) -> str:
    """Transcribe with the OpenAI Whisper API."""
    try:
        from openai import OpenAI
    except ImportError:
        sys.exit("error: openai not installed. Run: pip install openai")
    if not os.environ.get("OPENAI_API_KEY"):
        sys.exit("error: OPENAI_API_KEY is not set")

    client = OpenAI()
    with audio_path.open("rb") as fh:
        result = client.audio.transcriptions.create(model=model_name, file=fh)
    return result.text.strip()


# --------------------------------------------------------------------------- #
# Step 3: crosslinks + note assembly
# --------------------------------------------------------------------------- #
def existing_titles(vault: Path) -> list[str]:
    """Collect note titles (filename stems) already in the vault."""
    titles = set()
    for md in vault.rglob("*.md"):
        stem = md.stem
        # Skip templates and READMEs that are not real concepts.
        if stem.lower() in {"readme"} or md.parent.name == "_templates":
            continue
        titles.add(stem)
    # Longest first so multi-word titles win over their substrings.
    return sorted(titles, key=len, reverse=True)


def autolink(text: str, titles: list[str]) -> tuple[str, list[str]]:
    """Wrap whole-word title mentions in [[wikilinks]]. Returns (text, linked).

    Titles are processed longest-first so multi-word notes win over their
    substrings, and substitutions never reach into text that is already inside
    an existing [[wikilink]] (avoids nested brackets).
    """
    linked: list[str] = []
    link_span = re.compile(r"\[\[[^\]]*\]\]")

    for title in titles:
        if not title.strip():
            continue
        pattern = re.compile(r"\b" + re.escape(title) + r"\b", re.IGNORECASE)
        # Walk the text in segments split on existing links; only edit the gaps.
        out, last, did_link = [], 0, False
        for span in link_span.finditer(text):
            segment = text[last:span.start()]
            if not did_link and pattern.search(segment):
                segment = pattern.sub(f"[[{title}]]", segment, count=1)
                did_link = True
            out.append(segment)
            out.append(span.group(0))
            last = span.end()
        tail = text[last:]
        if not did_link and pattern.search(tail):
            tail = pattern.sub(f"[[{title}]]", tail, count=1)
            did_link = True
        out.append(tail)
        if did_link:
            text = "".join(out)
            linked.append(title)
    return text, linked


def paragraphize(transcript: str) -> str:
    """Break a wall-of-text transcript into readable sentence groups."""
    sentences = re.split(r"(?<=[.!?])\s+", transcript)
    paras, chunk = [], []
    for sentence in sentences:
        chunk.append(sentence)
        if len(chunk) >= 4:
            paras.append(" ".join(chunk))
            chunk = []
    if chunk:
        paras.append(" ".join(chunk))
    return "\n\n".join(paras)


def slugify(value: str) -> str:
    value = re.sub(r"[^\w\s-]", "", value).strip()
    value = re.sub(r"[\s]+", "-", value)
    return value[:80] or "tiktok-capture"


def build_note(metadata: dict, transcript: str, titles: list[str]) -> tuple[str, str]:
    """Return (filename, markdown) for the capture."""
    today = dt.date.today().isoformat()
    author = metadata.get("uploader") or metadata.get("channel") or "unknown"
    url = metadata.get("webpage_url") or metadata.get("original_url") or ""
    duration = metadata.get("duration")
    raw_title = (metadata.get("title") or "").strip()
    title = raw_title or f"TikTok by {author} {today}"

    linked_transcript, linked = autolink(paragraphize(transcript), titles)
    links_block = (
        "\n".join(f"- [[{name}]]" for name in linked)
        if linked
        else "- _No existing vault notes matched. Add links after review._"
    )
    duration_line = f"duration: {duration}\n" if duration else ""

    note = f"""---
type: source
status: inbox
created: {today}
source: tiktok
url: {url}
author: {author}
{duration_line}tags:
  - source/tiktok
---

# {title}

## Summary

- _Pending review. Write 2-3 lines on what this clip is actually about._

## Key Points

-

## Transcript

{linked_transcript}

## Links

{links_block}

## Source

- URL: {url}
- Author: {author}
- Captured: {today}

## Follow-Ups

- [ ] Confirm the auto-links above are correct
- [ ] Write the summary and key points
"""
    filename = f"{today}-{slugify(title)}.md"
    return filename, note


# --------------------------------------------------------------------------- #
# Step 4: file it
# --------------------------------------------------------------------------- #
def write_note(vault: Path, inbox: str, filename: str, markdown: str) -> Path:
    target_dir = vault / inbox
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / filename
    target.write_text(markdown, encoding="utf-8")
    return target


def process_url(url: str, args: argparse.Namespace, titles: list[str]) -> None:
    print(f"-> capturing {url}")
    with tempfile.TemporaryDirectory() as tmp:
        workdir = Path(tmp)
        audio, metadata = download_audio(url, workdir)
        print(f"   audio: {audio.name}  ({metadata.get('title', 'untitled')})")

        if args.transcriber == "openai":
            transcript = transcribe_openai(audio, args.openai_model)
        else:
            transcript = transcribe_local(audio, args.model)

        if not transcript:
            print("   warning: empty transcript (clip may have no speech)")
        filename, markdown = build_note(metadata, transcript, titles)
        target = write_note(Path(args.vault), args.inbox, filename, markdown)
    print(f"   saved: {target}")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("urls", nargs="*", help="One or more TikTok URLs")
    parser.add_argument("--url-file", help="Text file with one URL per line")
    parser.add_argument("--vault", required=True, help="Path to the Obsidian vault root")
    parser.add_argument(
        "--inbox", default="01-Inbox",
        help="Folder inside the vault to drop notes (default: 01-Inbox)",
    )
    parser.add_argument(
        "--transcriber", choices=["faster-whisper", "openai"],
        default="faster-whisper", help="Transcription backend",
    )
    parser.add_argument(
        "--model", default="base",
        help="faster-whisper model size (tiny/base/small/medium/large-v3)",
    )
    parser.add_argument(
        "--openai-model", default="whisper-1",
        help="OpenAI transcription model name",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    urls = list(args.urls)
    if args.url_file:
        urls += [
            line.strip()
            for line in Path(args.url_file).read_text(encoding="utf-8").splitlines()
            if line.strip() and not line.startswith("#")
        ]
    if not urls:
        sys.exit("error: provide at least one URL or --url-file")

    vault = Path(args.vault)
    if not vault.is_dir():
        sys.exit(f"error: vault path does not exist: {vault}")

    titles = existing_titles(vault)
    print(f"vault has {len(titles)} linkable note titles")

    for url in urls:
        try:
            process_url(url, args, titles)
        except SystemExit:
            raise
        except Exception as exc:  # keep going on a single bad link
            print(f"   failed: {url}: {exc}")


if __name__ == "__main__":
    main()

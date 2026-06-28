---
name: tiktok-to-obsidian-capture
description: Capture a TikTok link, transcribe the audio with Whisper, and turn it into an Obsidian source note with frontmatter, the full transcript, auto-generated wikilinks to existing vault notes, and a traceable source reference. Use when the user sends a TikTok URL they want saved into their vault or LLM wiki.
---

# TikTok To Obsidian Capture

## Overview

Turn a TikTok link into a clean, linked Obsidian note. Download the audio,
transcribe it, file it into the vault inbox, and crosslink it to concepts the
vault already knows about so the capture is immediately useful to an LLM wiki.

## The Tool

`scripts/tiktok_to_notes.py` runs the whole pipeline:

```
TikTok URL -> yt-dlp (audio + metadata) -> Whisper (transcript)
           -> Obsidian note -> auto-crosslink -> write to vault inbox
```

Run it directly:

```bash
python scripts/tiktok_to_notes.py "https://www.tiktok.com/@user/video/123" \
    --vault /path/to/Vault
```

Batch a list of links:

```bash
python scripts/tiktok_to_notes.py --url-file links.txt --vault /path/to/Vault
```

See `references/pipeline.md` for setup, backend choices, and flags.

## Workflow

1. Receive one or more TikTok URLs.
2. Run `tiktok_to_notes.py` with the user's vault path.
   - Default transcription is local `faster-whisper` (free, private).
   - Use `--transcriber openai` if the user prefers the Whisper API.
3. The tool writes a source note to the inbox with:
   - Frontmatter (`type`, `status: inbox`, `source: tiktok`, `url`, `author`).
   - A paragraphized transcript.
   - `[[wikilinks]]` to existing vault titles that appear in the transcript.
   - A Source block with the URL and author for provenance.
4. Review and enrich the note:
   - Write the Summary and Key Points (the tool leaves these as prompts).
   - Confirm the auto-links are correct; remove any false matches.
   - Add links the matcher could not infer.
5. Let the vault curator / Hermes move the note out of the inbox.

## Output Standard

Notes follow the same source-note shape as the rest of the vault:

```yaml
---
type: source
status: inbox
created: YYYY-MM-DD
source: tiktok
url: https://www.tiktok.com/@user/video/123
author: "@user"
tags:
  - source/tiktok
---
```

Sections: Summary, Key Points, Transcript, Links, Source, Follow-Ups.

## Guardrails

- Do not invent a transcript. If the clip has no speech, the transcript is empty
  and the note is marked for review — say so.
- Auto-links are best-effort title matches. Treat them as suggestions to confirm,
  not facts. Remove false positives before the note leaves the inbox.
- Do not fabricate a Summary or Key Points from the title alone; base them on the
  actual transcript.
- Respect the source. Keep the original URL and author so the capture stays
  attributable.
- Only download links the user actually sent. Do not crawl related videos.

## Resources

- `scripts/tiktok_to_notes.py` - the pipeline.
- `scripts/requirements.txt` - Python and system dependencies.
- `references/pipeline.md` - setup, transcription backends, and crosslink logic.
- `assets/prompt-cards.md` - ready-to-send capture prompts.

## Completion Criteria

Finish when the TikTok clip is saved as an Obsidian source note in the inbox,
the transcript is present, existing concepts are wikilinked, the source is
recorded, and the user knows where the note landed.

---
name: tiktok-to-obsidian-capture
description: Convert TikTok videos, captions, transcripts, and metadata into Obsidian-ready notes with titles, summaries, source trails, key insights, wikilinks, and tags. Use when capturing TikTok content for the vault.
---

# TikTok To Obsidian Capture

## Overview

Turn TikTok videos into useful Obsidian notes. Extract creator info, captions, key points, and video metadata, then file it into the right vault location with proper source attribution and tags.

## Capture Contract

For every TikTok capture, produce one of these outcomes:

- Create a new source note for the video.
- Create or update an existing project note if the TikTok relates to active work.
- Create one or more atomic notes with extracted insights linked to the source.
- Place the capture in inbox with a clear question when classification is impossible.

## Workflow

1. Read the incoming TikTok material (video link, caption, transcript, or saved metadata).
2. Identify the content type:
   - Educational/tutorial
   - Inspiration/idea
   - Creator commentary
   - Trend/cultural moment
   - Product/tool recommendation
   - Conversation or debate
   - Entertainment/other
3. Preserve provenance:
   - Source should say `tiktok`.
   - Include the TikTok URL, creator handle, video ID, and upload date when available.
   - Note if this is a duet, stitch, or reply to another video.
4. Extract and create the note:
   - Use clear filenames (creator-handle-topic-date format works well).
   - Use Obsidian-compatible Markdown.
   - Add frontmatter with metadata.
   - Add wikilinks to existing concepts when obvious.
   - Include transcript/captions if available.
5. Extract key value:
   - What was learned or observed?
   - Why is this worth keeping?
   - How does it connect to existing work?
6. Update related notes:
   - Add to a project note if the video advances active work.
   - Add to a map if the creator or topic is recurring.
7. Format for later:
   - Include a link back to the TikTok.
   - Note if the video is time-sensitive or evergreen.
   - Tag by creator, topic, and content type.

## Output Standard

New TikTok capture notes should include:

```yaml
---
type: source
status: inbox
created: YYYY-MM-DD
source: tiktok
creator: @handle
video_url: https://www.tiktok.com/@creator/video/ID
duration_seconds: 60
tags:
  - source/tiktok
  - creator/@handle
---
```

Then:

- **Video Title/Subject**
- **Creator & Link**
- **Summary** (what the video is about)
- **Key Points** (main takeaways)
- **Transcript/Captions** (if available)
- **Insights** (what's interesting or useful here)
- **Related Concepts** (wikilinks to existing notes)
- **Follow-ups** (any action items or questions)

## Guardrails

- Do not pretend to have watched the video or heard audio you didn't actually access.
- Do not over-organize tiny TikToks. A short inspirational quote can stay as a brief note.
- Do not create fake backlinks to notes that don't exist.
- Do not expose sensitive personal content from creators in public-facing outputs.
- Honor creator intent: don't misrepresent entertainment as education or vice versa.
- Ask one concise follow-up question if the capture cannot be filed responsibly.
- Note time-sensitive content (trending, limited-time offer, event-based) so you can decide later if it's still relevant.

## Data Extraction Tips

When working with TikTok metadata:

- **Captions and Text Overlay**: Use OCR or manual transcription for on-screen text.
- **Creator Handle**: Always preserve with @ symbol for future lookup.
- **Engagement Metrics**: Optional but useful (views, likes, comments count at capture time).
- **Related Videos**: Note if this is part of a series or conversation.
- **Audio/Sound**: Note the song or audio track if it's important context.

## Resources

- Read `references/capture-contract.md` for detailed examples and response formats.
- Use `assets/prompt-cards.md` when you need ready-to-use prompts for TikTok captures.

## Completion Criteria

Finish when the TikTok is saved as useful Markdown, linked where appropriate, metadata is preserved, and the user receives a short confirmation that makes the vault location obvious.

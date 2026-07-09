# TikTok Capture Prompt Cards

Ready-to-use prompts for converting TikTok content to Obsidian notes. Copy and paste these into your Hermes agent or Claude session to process TikTok captures.

---

## Card 1: Quick TikTok Capture

Use this for rapid TikTok processing:

```
I found a TikTok I want to save. Here's the info:

Creator: @[handle]
URL: [paste TikTok URL]
Caption: [paste caption text or describe video]
Key points: [1-3 main takeaways or topics]

Please convert this to an Obsidian source note with:
- Proper frontmatter (type: source, status: inbox, source: tiktok)
- Creator metadata
- Formatted summary and key points
- Relevant tags
- A wikilink to any related concepts if they exist

Return just the Markdown file ready to save.
```

---

## Card 2: Transcript + Metadata

Use this when you have the full transcript:

```
Convert this TikTok to an Obsidian note:

Creator: @[handle]
URL: [TikTok URL]
Posted: [date]
Duration: [seconds]
Sound: [song name/audio]

Original Caption:
[paste the creator's caption]

Video Transcript:
[paste exact transcript or captions]

Please create a source note with:
- Complete frontmatter including creator handle and video URL
- Summary section (1 paragraph)
- Key Points section (bullet list)
- Full transcript section (blockquote)
- Insights section (why this matters)
- Tags based on content type and topic
- Suggested related notes [[like this]]

Ready to paste into Obsidian.
```

---

## Card 3: Tutorial/Educational Video

Use for how-to or educational TikToks:

```
I'm capturing an educational TikTok:

Creator: @[handle]
Topic: [what it teaches]
URL: [TikTok URL]

Key steps covered:
1. [step]
2. [step]
3. [step]

Main takeaway: [what you'll remember]

Create an Obsidian source note that:
- Clearly separates the steps (Step 1, Step 2, etc.)
- Extracts actionable insights
- Tags it content-type/tutorial
- Suggests where it fits in my vault (e.g., [[Design Fundamentals]])
- Includes a [ ] checkbox if there's a follow-up action

Markdown ready to save.
```

---

## Card 4: Inspiration/Quote TikTok

Use for motivational, inspirational, or quote-based TikToks:

```
Capturing an inspirational TikTok:

Creator: @[handle]
Main quote or idea: "[quote or paraphrase]"
URL: [TikTok URL]
Why I saved it: [1-2 sentences]

Please create a note that:
- Highlights the main quote prominently (as a blockquote)
- Explains why this resonates
- Connects to existing concepts I care about
- Tags it appropriately (inspiration, motivation, etc.)
- Includes creator link

Format for Obsidian, ready to drop in.
```

---

## Card 5: Trend/Cultural Moment

Use for viral trends or time-sensitive content:

```
Capturing a trending TikTok:

Creator: @[handle]
Trend/Topic: [what's trending]
URL: [TikTok URL]
Why it matters: [brief context]
Timely until: [date estimate or "evergreen"]

Create a note that:
- Explains the context (what trend, why it's happening)
- Captures the creator's angle or commentary
- Marks it time-sensitive: true if relevant
- Includes suggestions for related existing concepts
- Tags it appropriately (trend, cultural-moment, etc.)

Markdown ready to save.
```

---

## Card 6: Creator Series/Multi-Part

Use when capturing one video from a series:

```
This TikTok is part of a series. Help me capture it properly:

Creator: @[handle]
Series Name: [name of series]
Video Number: [part 1 of 3, etc.]
URLs:
- Part 1: [URL]
- Part 2: [URL]
- Part 3: [URL]

This part is about: [topic]

Please create:
- One source note for this specific video
- Frontmatter noting it's part of a series
- Links to other parts using [[Part 1 - Title]] format
- Tags including creator and series name

Ready for Obsidian.
```

---

## Card 7: Batch TikTok Processing

Use when you have multiple TikToks to process:

```
I'm batch-processing several TikToks. Here's the list:

1. @creator1 - [caption/topic] - [URL]
2. @creator2 - [caption/topic] - [URL]
3. @creator3 - [caption/topic] - [URL]

For each one, create:
- Individual Obsidian source note
- Consistent frontmatter
- Proper tagging
- Basic summary (2-3 sentences)
- Key points if applicable
- Ready-to-paste Markdown

Use this format for each:

---FILE: creator-topic-date.md---
[Markdown content]
---END FILE---

So I can easily save each one.
```

---

## Card 8: TikTok with External Context

Use when the TikTok relates to existing work:

```
I'm capturing a TikTok that connects to a project:

Creator: @[handle]
URL: [TikTok URL]
Topic: [what it's about]
Relates to project: [[My Project Name]]

How it connects: [explain the connection]

Please create a source note that:
- Establishes the connection to the project
- Extracts specifically the relevant insights for that project
- Suggests adding it to the project note with a backlink
- Tags both source/tiktok and the project topic

Format for easy integration with my project.
```

---

## Card 9: Creator Deep Dive

Use when you're capturing multiple videos from one creator:

```
I'm tracking a creator: @[handle]

Videos I'm capturing:
1. [topic] - [URL]
2. [topic] - [URL]
3. [topic] - [URL]

Please:
- Create individual notes for each video
- Also create one [[Creators/handle]] index note
- Tag all videos with creator/@handle
- In the index note, list all videos captured with brief descriptions
- Suggest how this creator connects to my existing concepts

All in Markdown, ready to save.
```

---

## Card 10: Audio/Sound-Focused Capture

Use when the audio/sound is the important part:

```
Capturing a TikTok where the sound/audio is important:

Creator: @[handle]
URL: [TikTok URL]
Audio/Sound: [song name, podcast clip, dialogue, etc.]
Video content: [what visual is happening]

Why the sound matters: [context]

Please create a note that:
- Prominently features the audio information
- Includes the artist/source of the sound
- Notes if this is a trending sound
- Explains how video + audio work together
- Tags audio/[type] if relevant

Markdown ready.
```

---

## Usage Tips

1. **Copy-paste the whole card**: Easier than typing partial prompts
2. **Customize the fields**: Replace [brackets] with your actual info
3. **Chain them**: Use Card 7 (batch) when you have many to process
4. **Combine with others**: Use Card 8 if a TikTok also relates to a project
5. **Be specific**: More detail in your prompt = better organized notes

---

## Quick Checklist Before Sending

Before using a prompt card, make sure you have:

- [ ] TikTok URL or link
- [ ] Creator handle (@username)
- [ ] Caption or description of what's in the video
- [ ] Why you're saving it (topic, project, inspiration?)
- [ ] Any transcript/text if available
- [ ] Rough idea of content type (tutorial, inspiration, commentary, etc.)

Send the prompt and paste the Markdown result directly into your Obsidian vault.

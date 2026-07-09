# TikTok Capture Contract

## What Goes Into a TikTok Source Note

Every TikTok you capture becomes a source note with this structure:

### Frontmatter

```yaml
---
type: source
status: inbox
created: 2026-07-09
updated: 2026-07-09
source: tiktok
creator: @creator_handle
video_url: https://www.tiktok.com/@creator_handle/video/1234567890
video_id: 1234567890
duration_seconds: 60
tags:
  - source/tiktok
  - creator/@creator_handle
  - content-type/tutorial
---
```

### Body Structure

```markdown
## Video Title or Subject

**Creator:** [@handle](https://www.tiktok.com/@creator_handle)
**Posted:** Date
**Duration:** 60 seconds
**Sound:** Song Name by Artist (if relevant)

## Summary

One paragraph: what is this video about in plain language?

## Key Points

- Point 1
- Point 2
- Point 3

## Transcript / Captions

> [Exact captions or transcript if available]

## Insights

What makes this worth keeping in your vault? Why does it matter?

- Is it actionable?
- Does it challenge existing thinking?
- Is it a reference for later?
- Does it connect to a project?

## Related Notes

- [[Existing Concept 1]]
- [[Existing Concept 2]]

## Metadata

- **Views at capture:** X
- **Likes at capture:** X
- **Original caption:** [Creator's original text]
- **Hashtags:** #tag1 #tag2
- **Is part of series:** Yes/No (if yes, link to others)
- **Time-sensitive:** Yes/No (and why)

## Follow-ups

- [ ] Action item if there is one
- Question for creator or clarification needed?
```

## Capture Type Examples

### Example 1: Tutorial/Educational Video

```yaml
---
type: source
status: inbox
created: 2026-07-09
source: tiktok
creator: @designtips
video_url: https://www.tiktok.com/@designtips/video/1234567890
tags:
  - source/tiktok
  - creator/@designtips
  - content-type/tutorial
  - topic/design
---

## How to Use Grid Overlays for Better Composition

**Creator:** [@designtips](https://www.tiktok.com/@designtips)
**Posted:** July 2026
**Duration:** 45 seconds

## Summary

A quick tutorial on using grid overlays (rule of thirds) in photo composition to improve visual balance and create more engaging images.

## Key Points

- Enable grid overlay in your phone camera or design app
- Place important subjects on grid intersections, not center
- Use grid lines to align horizons and vertical elements
- Practice: take 5 photos with grid, 5 without, compare results

## Transcript

> "Grid overlays are your secret weapon. Instead of putting everything in the center, move your subject to where these lines intersect. Your photos instantly look more professional."

## Insights

This is foundational for photography and design. Good reminder to revisit composition fundamentals. Applicable to both phone photography and digital design work.

## Related Notes

- [[Photography Fundamentals]]
- [[Rule of Thirds]]
- [[Composition Techniques]]

## Follow-ups

- [ ] Apply grid overlay technique to next 5 photos
```

### Example 2: Inspiration/Idea TikTok

```yaml
---
type: source
status: inbox
created: 2026-07-09
source: tiktok
creator: @buildinpublic
video_url: https://www.tiktok.com/@buildinpublic/video/9876543210
tags:
  - source/tiktok
  - creator/@buildinpublic
  - content-type/inspiration
  - topic/entrepreneurship
---

## Starting a Business on $0 Budget

**Creator:** [@buildinpublic](https://www.tiktok.com/@buildinpublic)
**Posted:** July 2026
**Duration:** 60 seconds

## Summary

Creator shares three ways to validate a business idea with zero upfront investment: pre-sales, waiting lists, and landing pages.

## Key Points

- Pre-sell before building to test demand
- Use free landing page builders (Carrd, Linktree)
- Build a waiting list to measure interest
- Talk to 10 potential customers before building

## Insights

This challenges the idea that you need investment to start. Validates user interest first, which de-risks the whole venture. Directly applicable to current project brainstorming.

## Related Notes

- [[Lean Startup Methodology]]
- [[Customer Validation]]
- [[00-Projects/Current Project Name]]

## Follow-ups

- [ ] Apply pre-sales approach to Product X idea
```

### Example 3: Creator Commentary/Discussion

```yaml
---
type: source
status: inbox
created: 2026-07-09
source: tiktok
creator: @socialmediaexpert
video_url: https://www.tiktok.com/@socialmediaexpert/video/5555555555
tags:
  - source/tiktok
  - creator/@socialmediaexpert
  - content-type/commentary
  - topic/social-media
  - is-part-of-series: true
---

## Why Instagram Algorithm Favors Reels Over Static Posts

**Creator:** [@socialmediaexpert](https://www.tiktok.com/@socialmediaexpert)
**Posted:** July 2026
**Duration:** 90 seconds
**Series:** Part 3 of "Algorithm Decoded"

## Summary

Analysis of why Instagram's algorithm prioritizes video content (Reels) over static image posts in 2026, and what this means for content creators.

## Key Points

- Video drives higher engagement metrics
- Instagram's business model depends on watch time
- Reels compete with TikTok for users
- Static posts now secondary in algorithm priority

## Transcript

> "The algorithm isn't being mean to static posts. It's following the money. Video = watch time = ads = revenue. If you want reach in 2026, you have to post Reels."

## Insights

Important industry context. Affects content strategy decisions. Complements existing thinking about short-form video dominance.

## Related Notes

- [[Social Media Platforms/Instagram]]
- [[Algorithm Understanding]]
- [[Content Strategy/Video First]]
- See also: [[Part 1 - Platform Consolidation]], [[Part 2 - Watch Time Economics]]

## Metadata

- **Series:** Algorithm Decoded (Part 3)
- **Related creators:** [@platformanalyst](https://www.tiktok.com/@platformanalyst)
- **Time-sensitive:** Partially (algorithm changes frequently, but principles are stable)

## Follow-ups

- [ ] Watch Part 1 and 2 of this series
- [ ] Review current content mix - what % is video vs static?
```

## When to Use Each Capture Status

- **inbox**: New capture, not yet reviewed or filed
- **reference**: Stable information you'll reference repeatedly
- **evergreen**: Timeless content worth keeping long-term
- **archive**: Captured but lower priority, review later
- **skip**: Decided not to keep (mark before deleting)

## Integration With Project Notes

If a TikTok directly relates to an active project, also update the project note:

```markdown
## Related Captures

- [[TikTok Video Title - Creator]] (captured 2026-07-09)
```

Then in your project note, explain how this TikTok informs the work.

## Handling Private/Sensitive Content

If a TikTok contains personal information:

- Do not include full names of non-public figures
- Paraphrase rather than quote sensitive details
- Mark with `sensitive: true` in frontmatter
- File in a private vault section if needed
- Consider the creator's intent (educational vs. personal story)

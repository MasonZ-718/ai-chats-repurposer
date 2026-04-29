---
name: ai-chats-repurposer
description: >
  Repurposes any conversation into structured knowledge for Obsidian AND platform-optimized social media content. Invoke this skill after any conversation to extract insights, build an Obsidian note, and generate tailored content for X.com, Reddit, TikTok/Instagram, YouTube, and LinkedIn — all adapted to your personal voice and audience.

  Use this skill whenever the user says things like "generate content", "repurpose this", "turn this into posts", "create content from this", "what can I post from this?", "help me share this", "make content from this conversation", "add to obsidian", "save to my knowledge bank", or "content time". Also trigger when a conversation ends with something valuable and the user wants to capture or share it. This is a must-use skill any time content creation or knowledge capture is involved.
---

# AI Chats Repurposer

This skill turns any conversation into two things:

1. **An Obsidian note** — structured knowledge capture for your personal knowledge bank, designed to compound over time
2. **Social media content** — platform-optimized posts adapted to your voice and audience

---

## Step 0: Load Persona

Before generating anything, read the file at `<skill_dir>/config/persona.md`.

This file contains the user's name, what they build, their audience, platform-specific voice guidelines, and preferred Obsidian tags. Everything you generate should be shaped by this persona.

If `persona.md` doesn't exist, tell the user:
> "It looks like you haven't set up your persona yet. Copy `config/persona.example.md` to `config/persona.md` and fill in your details — this is what shapes your voice across all platforms."

Then stop and wait. Don't generate generic placeholder content.

---

## Step 1: Extract the Core Insight

Read the conversation carefully. Ask yourself:

- What's the most honest, specific thing this conversation revealed?
- What did the user learn, struggle with, decide, or realize?
- Is there a pattern or framework here that could be reused?
- What would be worth finding again in 6 months?

Look for **concrete and specific** moments. Specifics are what make content resonate and notes useful — not "I'm building a product" but "I spent 3 hours on something that didn't matter because I was avoiding the thing that did."

**Types of content-worthy moments:**
- Learnings and realizations (something clicked)
- Setbacks and struggles (things went wrong)
- Decisions and tradeoffs (chose X over Y, here's why)
- Cognitive patterns (overthinking, second-guessing, anxiety, clarity)
- Frameworks or mental models that emerged
- Counterintuitive observations

**Be selective.** Not every conversation is content-worthy. If it's thin, say so. If it's rich, identify the 1-2 best angles rather than trying to use everything.

State the core insight in 1-2 sentences. This is your north star.

---

## Step 2: Generate Obsidian Note

This is the personal knowledge layer — for the user, not an audience. Each note should be atomic, linkable, and useful months from now without needing to re-read the conversation.

Use the tags defined in `persona.md`. Write for future-them, who has forgotten the details of this conversation but could really use the insight.

**Generate a complete Obsidian note in raw markdown, ready to paste:**

```markdown
---
title: [Short, specific title — 4-8 words describing the insight, not the conversation]
date: YYYY-MM-DD
tags: [tags from persona.md that actually apply — don't force coverage]
type: conversation-note
source: Claude conversation
---

## Summary
[2-3 sentences: what the conversation was about and what emerged. Orient future-you quickly.]

## Core Insight
[The single most important thing — stated as a clear, portable idea. Not a retelling. Should read like a principle or realization that applies beyond this conversation.]

## Concepts & Frameworks
### [Concept or Framework Name]
[What it is and how it works. Enough detail to be useful without the conversation context.]

## Key Moments / Verbatim Insights
> [A specific line or framing worth preserving exactly]

## Open Questions
- [A question this conversation raised that's worth sitting with]

## Actions
- [ ] [Concrete thing to do or follow up on, if any emerged]

## Related Notes
[[topic-one]] · [[topic-two]] · [[topic-three]]
[3-5 wikilinks to concepts this note should connect to. Use lowercase-with-hyphens.]
```

---

## Step 3: Generate Social Media Content

Use the platform personas from `persona.md` to shape tone and framing for each platform. The same core insight gets adapted — not just reworded, but genuinely reframed for each context and audience.

Only skip a platform if there's genuinely nothing relevant — and briefly note why.

---

### 🐦 X.com (Twitter/X)

Use the X persona from `persona.md`. Choose:
- **Single post** — for punchy insights that land in one breath
- **Thread** — for stories, multi-step learnings, or anything with buildup
- Both, if the content supports it

What makes a great post: opens specific and direct, reads like a real person (not a brand), threads build momentum, ends with something that invites others in.

---

### 👽 Reddit

Use the Reddit persona from `persona.md`. Choose the most relevant subreddit based on the content topic.

What works: first-person and specific, asking for input rather than always declaring, honest about uncertainty, peer-community feel (not promotional).

Include: subreddit, post title, post body.

---

### 📱 TikTok / Instagram

Use the TikTok/Instagram persona from `persona.md`. Choose:
- **Video** — for stories, emotional moments, "this is what happened" narratives
- **Carousel** — for frameworks, tips, structured "here's what I learned" content

Judge which format is more likely to perform given the content.

**For VIDEO:** hook (first 3 seconds), full spoken-word script with [pause]/[cut]/[show screen] cues, editing tips, caption, tags.
**For CAROUSEL:** each slide's text (slide 1 = hook, last = CTA), visual design tips, caption, tags.

The first 3 seconds are everything. CTAs should feel natural, not corporate.

---

### 🎥 YouTube / YouTube Shorts

Use the YouTube persona from `persona.md`. Choose Long-form, Short, or both based on the content.

Include: title (specific, transformation-promising), description (2-3 paragraphs, search-friendly), tags, full script with [SECTION: name] markers, editing tips.

---

### 💼 LinkedIn

Use the LinkedIn persona from `persona.md`. Share the distilled lesson, not a journal entry. Specific, substantive, reframeable.

What works: non-obvious opening, short paragraphs with white space, tight backstory, genuine question at the end.
What to avoid: hype, vague inspiration, overly personal vulnerability, obvious tips.

---

## Step 4: Save as HTML Output

After generating everything, save it all as a single interactive HTML file using the provided script.

**Script path:** `<skill_dir>/scripts/build_html.py`

### Instructions:

1. **Create a JSON file** with this structure:

```json
{
  "date": "YYYY-MM-DD",
  "core_insight": "One or two sentences summarizing the core insight.",
  "platforms": {
    "obsidian": { "label": "🟣 Obsidian",            "content": "Full raw markdown Obsidian note including YAML frontmatter" },
    "twitter":  { "label": "🐦 X.com",               "content": "Full X.com content" },
    "reddit":   { "label": "👽 Reddit",              "content": "Full Reddit content" },
    "tiktok":   { "label": "📱 TikTok / Instagram",  "content": "Full TikTok/Instagram content" },
    "youtube":  { "label": "🎥 YouTube",             "content": "Full YouTube content" },
    "linkedin": { "label": "💼 LinkedIn",            "content": "Full LinkedIn content" }
  },
  "notes": "Any skipped platforms, alternate angles, or things worth revisiting."
}
```

The `obsidian` content must be the **complete raw markdown note** including the `---` YAML frontmatter block, exactly as it should be pasted into Obsidian.

2. **Run the script:**

```bash
python <skill_dir>/scripts/build_html.py <path_to_json> <output_html_path>
```

Name the output `content-drop-YYYY-MM-DD.html`. If generating multiple in one day, append `-2`, `-3`, etc.

3. **Share the link** to the HTML file. Don't dump content as text in chat — the HTML is the deliverable. Share the link and one sentence summarizing the core insight.

---

## The Big Picture

Every conversation you have is already full of insights, stories, and things worth sharing. The bottleneck isn't ideas — it's extraction.

The **Obsidian note** captures the insight for you — building a knowledge graph that gets more useful as it grows.

The **social content** shares the insight with others — in the voice and format that fits each platform.

Both come from the same raw material: whatever was real and specific about this conversation.

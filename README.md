# ai-chats-repurposer

A Claude skill that turns any AI conversation into two things:

1. **An Obsidian note** — structured knowledge capture for your personal knowledge bank, designed to compound over time
2. **Social media content** — platform-optimized posts for X.com, Reddit, TikTok/Instagram, YouTube, and LinkedIn — all adapted to your voice and audience

Every conversation you have with AI is already full of insights, frameworks, and stories worth sharing. This skill extracts them automatically.

---

## How it works

After any conversation, just say:

> "generate content from this"

or

> "content time"

The skill will:
- Read your persona config to understand your voice and audience
- Extract the core insight from the conversation
- Generate an Obsidian note (with YAML frontmatter, frameworks, wikilinks, open questions, and action checkboxes)
- Generate platform-specific posts for all 5 platforms
- Output everything as a clean HTML file with tabs per platform and one-click copy buttons

---

## Installation

### Option 1: Install the .skill file (Cowork / Claude desktop)

1. Download `ai-chats-repurposer.skill` from the [Releases](../../releases) page
2. Double-click the `.skill` file or drag it into the Claude desktop app

### Option 2: Install manually (Claude Code)

1. Clone this repo:
   ```bash
   git clone https://github.com/MasonZ-718/ai-chats-repurposer
   ```
2. Copy the folder to your Claude skills directory:
   ```bash
   cp -r ai-chats-repurposer ~/.claude/skills/
   ```

---

## Setup: Configure your persona

The skill reads `config/persona.md` to understand who you are and how to write for your audience. Without it, the skill won't generate content.

1. Copy the example file:
   ```bash
   cp config/persona.example.md config/persona.md
   ```

2. Open `config/persona.md` and fill in:
   - Who you are and what you build
   - Your audience and what they care about
   - How you show up on each platform (tone, angle, format preferences)
   - Your Obsidian tags

3. That's it. The skill adapts everything — X threads, Reddit posts, TikTok scripts, YouTube scripts, LinkedIn posts, and Obsidian notes — to your persona automatically.

> **Note:** `config/persona.md` is in `.gitignore` by default. If you're forking this publicly, you might want to keep your persona private. Or go ahead and commit it — building in public means being open about your voice too.

---

## Output

Every run produces a `content-drop-YYYY-MM-DD.html` file with:

| Tab | What's inside |
|-----|--------------|
| 🟣 Obsidian | Paste-ready markdown note with YAML frontmatter, frameworks, wikilinks, action checkboxes |
| 🐦 X.com | Thread or single post in your builder voice |
| 👽 Reddit | Vulnerable, community-first post with subreddit suggestion |
| 📱 TikTok / Instagram | Video script or carousel — whichever fits the content better |
| 🎥 YouTube | Short and/or long-form script with title, description, and tags |
| 💼 LinkedIn | Distilled professional version |

Each tab has a **one-click copy button**. The Obsidian tab copies raw markdown — paste straight into a new note.

---

## The Obsidian note structure

Each note is built for long-term accumulation:

```markdown
---
title: Short specific title
date: YYYY-MM-DD
tags: [your-tags]
type: conversation-note
source: Claude conversation
---

## Summary
## Core Insight
## Concepts & Frameworks
## Key Moments / Verbatim Insights
## Open Questions
## Actions
## Related Notes [[wikilinks]]
```

Over time, these notes connect into a knowledge graph. Six months in, searching any tag surfaces a cluster of linked insights — built automatically from conversations you were already having.

---

## Requirements

- Claude (Cowork, Claude Code, or Claude.ai)
- Python 3 (for the HTML generator script)

---

## Built by

[@masonsx718](https://x.com/masonsx718) — building mental health products in public.

If this is useful to you, leave a comment or star the repo. I'll keep improving it.

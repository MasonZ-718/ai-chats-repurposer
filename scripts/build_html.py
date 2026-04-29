#!/usr/bin/env python3
"""
build_html.py — AI Chats Repurposer HTML Output Generator

Usage:
  python build_html.py <input_json> <output_html>

input_json format:
{
  "date": "2026-04-25",
  "core_insight": "...",
  "platforms": {
    "obsidian": { "label": "🟣 Obsidian",            "content": "raw markdown note" },
    "twitter":  { "label": "🐦 X.com",               "content": "..." },
    "reddit":   { "label": "👽 Reddit",              "content": "..." },
    "tiktok":   { "label": "📱 TikTok / Instagram",  "content": "..." },
    "youtube":  { "label": "🎥 YouTube",             "content": "..." },
    "linkedin": { "label": "💼 LinkedIn",            "content": "..." }
  },
  "notes": "..."
}
"""

import json
import sys
import html
from datetime import date


def md_to_html(text):
    """Lightweight markdown to HTML for social content panels."""
    import re
    lines = text.split('\n')
    result = []
    in_code = False
    code_buf = []

    for line in lines:
        if line.startswith('```'):
            if in_code:
                in_code = False
                result.append('<pre><code>' + html.escape('\n'.join(code_buf)) + '</code></pre>')
                code_buf = []
            else:
                in_code = True
            continue
        if in_code:
            code_buf.append(line)
            continue

        if line.startswith('### '):
            result.append(f'<h3>{html.escape(line[4:])}</h3>')
        elif line.startswith('## '):
            result.append(f'<h2>{html.escape(line[3:])}</h2>')
        elif line.startswith('# '):
            result.append(f'<h1>{html.escape(line[2:])}</h1>')
        elif line.strip() in ('---', '***', '___'):
            result.append('<hr>')
        elif line.startswith('> '):
            result.append(f'<blockquote>{html.escape(line[2:])}</blockquote>')
        elif re.match(r'^[-*] ', line):
            result.append(f'<li>{html.escape(line[2:])}</li>')
        elif re.match(r'^\d+[./] ', line):
            stripped = re.sub(r'^\d+[./] ', '', line)
            result.append(f'<li>{html.escape(stripped)}</li>')
        elif re.match(r'^- \[ \] ', line):
            result.append(f'<li class="task">☐ {html.escape(line[6:])}</li>')
        elif line.strip() == '':
            result.append('<br>')
        else:
            processed = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', html.escape(line))
            processed = re.sub(r'\*(.+?)\*', r'<em>\1</em>', processed)
            processed = re.sub(r'`(.+?)`', r'<code>\1</code>', processed)
            # Obsidian wikilinks [[link]]
            processed = re.sub(r'\[\[(.+?)\]\]', r'<span class="wikilink">[[\1]]</span>', processed)
            result.append(f'<p>{processed}</p>')

    return '\n'.join(result)


def build(data, output_path):
    today = data.get('date', str(date.today()))
    core_insight = html.escape(data.get('core_insight', ''))
    notes = md_to_html(data.get('notes', ''))
    platforms = data.get('platforms', {})

    PLATFORM_ORDER = ['obsidian', 'twitter', 'reddit', 'tiktok', 'youtube', 'linkedin']
    PLATFORM_COLORS = {
        'obsidian': '#7c3aed',
        'twitter':  '#1d9bf0',
        'reddit':   '#ff4500',
        'tiktok':   '#fe2c55',
        'youtube':  '#ff0000',
        'linkedin': '#0a66c2',
    }

    tabs_html = ''
    panels_html = ''

    for i, key in enumerate(PLATFORM_ORDER):
        if key not in platforms:
            continue
        p = platforms[key]
        label = p.get('label', key)
        content_raw = p.get('content', '')
        color = PLATFORM_COLORS.get(key, '#888')
        active = 'active' if i == 0 else ''

        if key == 'obsidian':
            # Obsidian: show raw markdown in a code block (paste-ready), rendered view toggle
            content_display = f'<pre class="obsidian-raw"><code>{html.escape(content_raw)}</code></pre>'
            panel_body = f'''
<div class="obsidian-hint">📋 Copy this and paste directly into a new Obsidian note — YAML frontmatter and all.</div>
{content_display}
'''
        else:
            content_display = md_to_html(content_raw)
            panel_body = f'<div class="panel-body">{content_display}</div>'

        tabs_html += f'<button class="tab {active}" data-target="{key}" style="--accent:{color}">{label}</button>\n'

        panels_html += f'''
<div class="panel {active}" id="panel-{key}">
  <div class="panel-header">
    <span class="panel-title">{label}</span>
    <button class="copy-btn" data-content="{html.escape(content_raw)}" onclick="copyContent(this)">Copy</button>
  </div>
  {panel_body}
</div>
'''

    html_out = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Content Drop — {today}</title>
<style>
  :root {{
    --bg: #0f0f13;
    --surface: #1a1a22;
    --surface2: #24242f;
    --border: #2e2e3a;
    --text: #e8e8f0;
    --text-muted: #888899;
    --accent: #7c3aed;
    --radius: 10px;
    --font: -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
    --mono: 'SF Mono', 'Fira Code', 'Cascadia Code', monospace;
  }}
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  body {{
    background: var(--bg);
    color: var(--text);
    font-family: var(--font);
    font-size: 15px;
    line-height: 1.6;
    padding: 32px 20px;
    min-height: 100vh;
  }}
  .container {{ max-width: 860px; margin: 0 auto; }}

  .header {{ margin-bottom: 28px; }}
  .header h1 {{ font-size: 22px; font-weight: 700; margin-bottom: 4px; }}
  .header .date {{ font-size: 13px; color: var(--text-muted); }}

  .insight-box {{
    background: var(--surface);
    border: 1px solid var(--border);
    border-left: 4px solid var(--accent);
    border-radius: var(--radius);
    padding: 16px 20px;
    margin-bottom: 28px;
  }}
  .insight-box .label {{
    font-size: 11px; font-weight: 600;
    text-transform: uppercase; letter-spacing: 0.08em;
    color: var(--accent); margin-bottom: 6px;
  }}

  .tabs {{
    display: flex; gap: 6px; flex-wrap: wrap; margin-bottom: 16px;
  }}
  .tab {{
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 20px;
    color: var(--text-muted);
    cursor: pointer; font-size: 13px; font-weight: 500;
    padding: 7px 16px;
    transition: all 0.15s;
    font-family: var(--font);
  }}
  .tab:hover {{ border-color: var(--accent); color: var(--text); }}
  .tab.active {{ background: var(--accent); border-color: var(--accent); color: #fff; }}

  .panel {{ display: none; }}
  .panel.active {{ display: block; }}

  .panel-header {{
    display: flex; align-items: center;
    justify-content: space-between; margin-bottom: 12px;
  }}
  .panel-title {{ font-size: 17px; font-weight: 600; }}

  .copy-btn {{
    background: var(--surface2);
    border: 1px solid var(--border);
    border-radius: 6px;
    color: var(--text-muted); cursor: pointer;
    font-size: 12px; font-weight: 500;
    padding: 5px 14px;
    transition: all 0.15s;
    font-family: var(--font);
  }}
  .copy-btn:hover {{ color: var(--text); border-color: var(--text-muted); }}
  .copy-btn.copied {{ color: #4caf82; border-color: #4caf82; }}

  /* Social content panel */
  .panel-body {{
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: var(--radius);
    padding: 20px 24px;
    overflow-wrap: break-word;
  }}
  .panel-body h1, .panel-body h2, .panel-body h3 {{ margin: 16px 0 8px; }}
  .panel-body h2 {{ font-size: 16px; }}
  .panel-body h3 {{ font-size: 13px; color: var(--text-muted); text-transform: uppercase; letter-spacing: 0.05em; }}
  .panel-body p {{ margin: 6px 0; }}
  .panel-body li {{ margin: 4px 0 4px 20px; }}
  .panel-body hr {{ border: none; border-top: 1px solid var(--border); margin: 16px 0; }}
  .panel-body pre {{
    background: var(--surface2); border: 1px solid var(--border);
    border-radius: 6px; padding: 14px 16px;
    overflow-x: auto; margin: 12px 0;
  }}
  .panel-body code {{
    font-family: var(--mono); font-size: 13px;
    color: #c8d3f5; white-space: pre-wrap;
  }}
  .panel-body blockquote {{
    border-left: 3px solid var(--accent);
    padding: 8px 16px; margin: 12px 0;
    background: var(--surface2); border-radius: 0 6px 6px 0;
    color: var(--text-muted); font-style: italic;
  }}
  .panel-body strong {{ color: var(--text); }}
  .panel-body em {{ color: #c8a4f0; }}

  /* Obsidian panel — raw markdown code view */
  .obsidian-hint {{
    font-size: 13px; color: var(--text-muted);
    margin-bottom: 12px;
    padding: 10px 14px;
    background: rgba(124, 58, 237, 0.1);
    border: 1px solid rgba(124, 58, 237, 0.3);
    border-radius: 6px;
  }}
  .obsidian-raw {{
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: var(--radius);
    padding: 20px 24px;
    overflow-x: auto;
    white-space: pre-wrap;
    word-break: break-word;
  }}
  .obsidian-raw code {{
    font-family: var(--mono);
    font-size: 13.5px;
    line-height: 1.7;
    color: #d4d4d4;
    white-space: pre-wrap;
  }}
  /* YAML frontmatter highlight */
  .obsidian-raw code {{
    background: none;
  }}
  .wikilink {{
    color: #a78bfa;
    font-weight: 500;
  }}
  .task {{ list-style: none; }}

  .notes-section {{
    margin-top: 28px;
    background: var(--surface); border: 1px solid var(--border);
    border-radius: var(--radius); padding: 16px 20px;
  }}
  .notes-section .label {{
    font-size: 11px; font-weight: 600;
    text-transform: uppercase; letter-spacing: 0.08em;
    color: var(--text-muted); margin-bottom: 10px;
  }}
</style>
</head>
<body>
<div class="container">

  <div class="header">
    <h1>📣 Content Drop</h1>
    <div class="date">{today}</div>
  </div>

  <div class="insight-box">
    <div class="label">🔍 Core Insight</div>
    <p>{core_insight}</p>
  </div>

  <div class="tabs">
    {tabs_html}
  </div>

  {panels_html}

  {"<div class='notes-section'><div class='label'>📝 Notes</div>" + notes + "</div>" if notes.strip() else ""}

</div>
<script>
  // Tab switching — also updates active tab color to platform accent
  document.querySelectorAll('.tab').forEach(tab => {{
    tab.addEventListener('click', () => {{
      document.querySelectorAll('.tab').forEach(t => t.classList.remove('active'));
      document.querySelectorAll('.panel').forEach(p => p.classList.remove('active'));
      tab.classList.add('active');
      const accent = tab.style.getPropertyValue('--accent');
      document.documentElement.style.setProperty('--accent', accent);
      document.getElementById('panel-' + tab.dataset.target).classList.add('active');
    }});
  }});

  function copyContent(btn) {{
    const text = btn.getAttribute('data-content');
    navigator.clipboard.writeText(text).then(() => {{
      btn.textContent = 'Copied!';
      btn.classList.add('copied');
      setTimeout(() => {{ btn.textContent = 'Copy'; btn.classList.remove('copied'); }}, 2000);
    }});
  }}
</script>
</body>
</html>"""

    with open(output_path, 'w') as f:
        f.write(html_out)
    print(f"✅ HTML saved to: {output_path}")


if __name__ == '__main__':
    if len(sys.argv) != 3:
        print("Usage: python build_html.py <input.json> <output.html>")
        sys.exit(1)
    with open(sys.argv[1]) as f:
        data = json.load(f)
    build(data, sys.argv[2])

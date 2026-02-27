# Branded Markdown Editor & Presenter

A lightweight, self-hosted web tool for writing markdown and presenting it with your company's branding — logo, colors, tagline, and language.

No live rendering during editing. Clean, distraction-free writing. One-click branded presentation mode.

## Features

- **Raw markdown editor** — monospaced, no live preview, no distractions
- **Branded presentation mode** — renders markdown with your company colors, logo, and typography
- **Save / Load** — download as `.md`, open files from disk
- **Keyboard shortcuts** — `Ctrl+S` save, `Ctrl+Enter` present, `Escape` close
- **Print-friendly** — clean print styles in presentation mode
- **Config-driven branding** — all visual customization via a single JSON file
- **AI-agent ready** — includes structured instructions for automated branding setup

## Quick Start

```bash
pip install flask
python app.py
```

Open **http://localhost:5000**.

## Branding

All customization happens in the `branding/` directory — **no code changes needed**.

### 1. Add Your Logo

Drop your logo file (`.png`, `.jpg`, `.svg`, or `.webp`) into:

```
branding/logo/
```

It will be auto-detected and displayed in the toolbar and presentation mode.

### 2. Set Your Colors

Edit `branding/brand.json`:

```json
{
  "company_name": "Your Company",
  "tagline": "your · tagline · here",
  "colors": {
    "primary": "#8ab528",
    "primary_dark": "#6f9420",
    "dark": "#4a4a4a"
  }
}
```

Only include the fields you want to override — defaults are applied automatically.

### 3. Change Language (Optional)

Set `"lang"` and override `"labels"` in `brand.json`. See `.ai/BRANDING_GUIDE.md` for a full German example.

## AI Agent Setup

This project is designed to be configured by AI coding agents (Claude, Copilot, Cursor, etc.). The agents can:

1. Read the logo from `branding/logo/`
2. Analyze reference images in `branding/reference/` to extract brand colors
3. Update `branding/brand.json` accordingly

Instructions for agents are in:

| File | Purpose |
|---|---|
| `AGENTS.md` | Entry point — what to do and where |
| `.ai/BRANDING_GUIDE.md` | Detailed field-by-field branding reference |
| `.ai/COLOR_EXTRACTION.md` | How to derive a palette from reference images |

### Example Workflow

```
1. Clone this repo
2. Drop your logo into branding/logo/
3. Optionally add brand screenshots to branding/reference/
4. Ask your AI agent: "Apply our branding to this project"
5. Run: python app.py
```

## Project Structure

```
branded-md-editor/
├── app.py                    # Flask application
├── branding/
│   ├── brand.json            # Brand configuration
│   ├── logo/                 # Your logo goes here
│   └── reference/            # Style reference images for AI agents
├── static/                   # Static assets
├── .ai/
│   ├── BRANDING_GUIDE.md     # Detailed branding instructions
│   └── COLOR_EXTRACTION.md   # Color extraction from images
├── AGENTS.md                 # AI agent entry point
└── README.md
```

## Requirements

- Python 3.7+
- Flask (`pip install flask`)

## License

MIT

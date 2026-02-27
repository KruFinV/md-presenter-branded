# AI Agent Instructions

This project is a **branded markdown editor** with a presentation mode. It is designed to be customized with your company's visual identity — logo, colors, tagline, and language — without changing any application logic.

All branding is driven by configuration files in the `branding/` directory.

## Project Structure

```
branded-md-editor/
├── app.py                        # Flask application (DO NOT MODIFY for branding)
├── branding/
│   ├── brand.json                # ← Color palette, company name, tagline, UI labels
│   ├── logo/                     # ← Drop your logo file here (png/jpg/svg/webp)
│   │   └── .gitkeep
│   └── reference/                # ← Drop style reference images here
│       └── .gitkeep
├── static/                       # Static assets (reserved for future use)
├── .ai/
│   ├── BRANDING_GUIDE.md         # Detailed branding instructions
│   └── COLOR_EXTRACTION.md       # How to extract colors from reference images
├── README.md
└── AGENTS.md                     # This file
```

## Quick Start for Agents

### Task: Apply company branding

1. **Check `branding/logo/`** — if a logo file exists, it will be auto-detected and displayed.
2. **Check `branding/reference/`** — if reference images (screenshots, brand guides, color swatches) exist, use them to extract the color palette.
3. **Edit `branding/brand.json`** — update colors, company name, tagline, and optionally translate labels.
4. **Never modify `app.py`** — all visual customization is in `brand.json`.

For detailed instructions, read:
- `.ai/BRANDING_GUIDE.md` — full guide on what each field does
- `.ai/COLOR_EXTRACTION.md` — how to derive colors from reference images

### Task: Add a logo

Place the logo file (any of: `.png`, `.jpg`, `.jpeg`, `.svg`, `.webp`) into `branding/logo/`. The app auto-detects the first image file in that directory. No code changes needed.

### Task: Change language

Edit the `"lang"` field and all entries under `"labels"` in `branding/brand.json`. A German example is provided in `.ai/BRANDING_GUIDE.md`.

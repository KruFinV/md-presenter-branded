# Branding Guide

This document explains how to customize the editor's visual identity by editing `branding/brand.json`. **No application code changes are required.**

## File: `branding/brand.json`

### Top-Level Fields

| Field | Type | Description |
|---|---|---|
| `company_name` | string | Displayed in toolbar (when no logo), presentation footer, and browser tab |
| `tagline` | string | Shown in the presentation topbar and footer (e.g. `"accounting · regulatory · data"`) |
| `lang` | string | HTML `lang` attribute (`"en"`, `"de"`, `"fr"`, etc.) |

### Colors Object

All CSS color values are applied as CSS custom properties. The editor, presentation mode, and all UI elements reference these variables.

| Key | Used For | Guidance |
|---|---|---|
| `primary` | Buttons, links, accents, table headers, list markers, blockquote borders, focus rings, H1 underline | The **dominant brand color**. Extract from logo or brand guide. |
| `primary_dark` | Hover states, H2 headings, link color | A **10–20% darker** variant of `primary`. |
| `primary_light` | Reserved for future light accents | A **lighter** variant of `primary`. |
| `dark` | H1/H3 headings, bold text, toolbar company name | Usually dark grey or near-black. Use the **darkest non-black color** from the logo. |
| `bg` | Page background | Keep very light (`#f5f6f8` to `#fafbfc` range). |
| `card` | Editor background, toolbar, presentation topbar | Typically `#ffffff`. |
| `border` | Borders throughout the UI | Light grey, e.g. `#e2e5ea`. |
| `text` | Body text | Dark, high-contrast. `#2c2c2c` to `#1a1a1a`. |
| `text_muted` | Secondary text, footer hints, tagline | Medium grey, e.g. `#6b7280`. |

### Labels Object

All user-facing strings. Override any or all to localize the UI.

| Key | Default (English) | Description |
|---|---|---|
| `editor_title` | `"MD Editor"` | Toolbar subtitle next to logo |
| `btn_open` | `"Open"` | Open file button |
| `btn_save` | `"Save"` | Save file button |
| `btn_present` | `"Present"` | Presentation mode button |
| `btn_print` | `"Print"` | Print button in presentation |
| `btn_close` | `"Close"` | Close presentation button |
| `placeholder` | (see default) | Editor placeholder text |
| `footer_hint` | `"Ctrl+Enter to present · Ctrl+S to save"` | Editor footer hint |
| `chars` | `"characters"` | Character count label |
| `words` | `"words"` | Word count label |
| `toast_saved` | `"File saved."` | Save confirmation toast |
| `toast_loaded` | `"Loaded:"` | File load toast prefix |
| `toast_empty` | `"Nothing to present..."` | Empty editor toast |
| `open_title` | `"Open .md file"` | Open button tooltip |
| `save_title` | `"Save as .md"` | Save button tooltip |
| `present_title` | `"Presentation mode"` | Present button tooltip |

### Example: German Localization

```json
{
  "lang": "de",
  "labels": {
    "editor_title": "MD-Editor",
    "btn_open": "Öffnen",
    "btn_save": "Speichern",
    "btn_present": "Präsentieren",
    "btn_print": "Drucken",
    "btn_close": "Schließen",
    "placeholder": "Hier Markdown schreiben...\n\n# Überschrift 1\n## Überschrift 2\n\n**fett** und *kursiv*\n\n- Aufzählung\n- wie diese\n\n> Ein Zitat",
    "footer_hint": "Strg+Enter für Präsentation · Strg+S zum Speichern",
    "chars": "Zeichen",
    "words": "Wörter",
    "toast_saved": "Datei gespeichert.",
    "toast_loaded": "Geladen:",
    "toast_empty": "Nichts zu präsentieren — schreiben Sie zuerst Markdown.",
    "open_title": ".md-Datei öffnen",
    "save_title": "Als .md speichern",
    "present_title": "Präsentationsmodus"
  }
}
```

## Logo

Place **one** image file in `branding/logo/`. Supported formats: `.png`, `.jpg`, `.jpeg`, `.svg`, `.webp`.

The app auto-detects the first image found in that directory. When a logo is present:
- It replaces the text company name in the toolbar
- It appears in the presentation mode topbar

When no logo is present, the `company_name` text is shown instead.

**Recommended logo specs:**
- Horizontal / landscape orientation
- Transparent background (PNG/SVG preferred)
- Minimum 200px wide for crisp display at 32–36px height

## What NOT to Change

- **`app.py`** — all branding is config-driven; the application logic must remain untouched
- **CSS variable names** — only change the values in `brand.json`, not the variable names in the HTML template
- **File structure** — the app expects `branding/brand.json` and `branding/logo/` at those exact paths

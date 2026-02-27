# Color Extraction from Reference Images

This guide explains how an AI agent should derive a color palette from images placed in `branding/reference/`.

## Purpose of Reference Images

Users can place images in `branding/reference/` to communicate their desired visual style. These may include:

- **Company logos** — to extract primary and dark brand colors
- **Brand guidelines / style guides** — showing official color palettes
- **Screenshots of existing tools** — to match an established look
- **Color swatches or mood boards** — to set the overall tone

## Extraction Process

### Step 1: Identify the Reference Material

Look at all images in `branding/reference/`. Determine which type of reference each image is:

- **Logo image** → Extract dominant colors for `primary` and `dark`
- **Style guide / palette** → Read color values directly if visible
- **Screenshot** → Sample accent colors, background tones, and text colors
- **Mood board** → Determine the overall warm/cool tone and saturation level

### Step 2: Extract Colors

For each color slot in `brand.json`, derive a value:

| Slot | How to Extract |
|---|---|
| `primary` | The **most prominent non-neutral color** in the logo or brand material. This is the main accent color — often used for buttons and highlights. |
| `primary_dark` | Take `primary` and darken it by 10–20%. If the brand guide shows a dark variant, use that. Tools: adjust HSL lightness down by 10–15 points. |
| `primary_light` | Take `primary` and lighten it by 15–25%. Used for subtle highlights. |
| `dark` | The **darkest color** in the logo or brand material that isn't pure black. Often a dark grey like `#4a4a4a` or a dark brand color. Used for headings. |
| `bg` | Keep as a very light neutral (`#f5f6f8` to `#fafbfc`). Only adjust if the reference shows a warm (`#faf8f5`) or cool (`#f5f7fa`) preference. |
| `card` | Almost always `#ffffff`. Only change if the reference shows off-white cards. |
| `border` | Light grey. `#e2e5ea` works for most brands. Warm brands: `#e8e4df`. Cool brands: `#dde3ea`. |
| `text` | Dark grey or near-black for readability. `#2c2c2c` default. |
| `text_muted` | Medium grey. `#6b7280` default. Adjust warmth to match brand. |

### Step 3: Validate Contrast

Ensure sufficient contrast for accessibility:
- `text` on `card` → minimum 7:1 ratio (WCAG AAA)
- `primary` on `card` → minimum 4.5:1 ratio for button text readability
- If `primary` is too light for white text, the button text may need to be dark — but since the CSS uses white button text, pick a `primary` that is medium-to-dark (HSL lightness ≤ 55%)

### Step 4: Write brand.json

Update only the `colors` object in `branding/brand.json`. Example:

```json
{
  "colors": {
    "primary": "#8ab528",
    "primary_dark": "#6f9420",
    "primary_light": "#a8d34a",
    "dark": "#4a4a4a"
  }
}
```

You only need to include the keys you want to override — the app merges your values with sensible defaults.

## Examples

### From a green + dark grey logo

Reference: logo with olive-green text and dark grey wordmark

```json
{
  "primary": "#8ab528",
  "primary_dark": "#6f9420",
  "primary_light": "#a8d34a",
  "dark": "#4a4a4a"
}
```

### From a blue corporate brand

Reference: screenshot showing navy blue headers, light blue accents

```json
{
  "primary": "#2563eb",
  "primary_dark": "#1d4ed8",
  "primary_light": "#60a5fa",
  "dark": "#1e293b"
}
```

### From a warm orange/red brand

Reference: mood board with terracotta and warm neutrals

```json
{
  "primary": "#ea580c",
  "primary_dark": "#c2410c",
  "primary_light": "#fb923c",
  "dark": "#44403c",
  "bg": "#faf8f5",
  "border": "#e7e0d8"
}
```

## Tips for Agents

1. **When in doubt, use the logo** — the logo is the strongest brand signal
2. **Don't over-extract** — the `bg`, `card`, `border`, `text`, and `text_muted` defaults work for 90% of brands. Only override them if the reference clearly indicates a warm or cool tone.
3. **Always copy the logo file to `branding/logo/`** if it's only in `branding/reference/` — the app only looks in `branding/logo/` for the displayed logo.
4. **Test by running the app** — `pip install flask && python app.py` → check http://localhost:5000

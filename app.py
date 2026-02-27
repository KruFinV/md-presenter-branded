"""
Branded Markdown Editor & Presenter
A lightweight, self-hosted markdown editor with branded presentation mode.

Branding is fully config-driven — see branding/brand.json.
Run:  pip install flask && python app.py
Then: http://localhost:5000
"""

from flask import Flask, render_template_string, send_from_directory, jsonify
import os, json, glob

app = Flask(__name__, static_folder="static")

# ── Load brand config ──
BRAND_CONFIG_PATH = os.path.join(os.path.dirname(__file__), "branding", "brand.json")
DEFAULT_BRAND = {
    "company_name": "Markdown Presenter",
    "tagline": "write · present · share",
    "colors": {
        "primary": "#3b82f6",
        "primary_dark": "#2563eb",
        "primary_light": "#60a5fa",
        "dark": "#374151",
        "bg": "#f7f8fa",
        "card": "#ffffff",
        "border": "#e2e5ea",
        "text": "#2c2c2c",
        "text_muted": "#6b7280"
    },
    "lang": "en",
    "labels": {
        "editor_title": "MD Editor",
        "btn_open": "Open",
        "btn_save": "Save",
        "btn_present": "Present",
        "btn_print": "Print",
        "btn_close": "Close",
        "placeholder": "Start writing markdown here...\n\n# Heading 1\n## Heading 2\n\n**bold** and *italic*\n\n- bullet points\n- like this\n\n> A blockquote\n\n| Column A | Column B |\n|----------|----------|\n| Cell 1   | Cell 2   |",
        "footer_hint": "Ctrl+Enter to present · Ctrl+S to save",
        "chars": "characters",
        "words": "words",
        "toast_saved": "File saved.",
        "toast_loaded": "Loaded:",
        "toast_empty": "Nothing to present — write some markdown first.",
        "open_title": "Open .md file",
        "save_title": "Save as .md",
        "present_title": "Presentation mode"
    }
}

def load_brand():
    brand = DEFAULT_BRAND.copy()
    if os.path.exists(BRAND_CONFIG_PATH):
        with open(BRAND_CONFIG_PATH, "r", encoding="utf-8") as f:
            user_brand = json.load(f)
        # Deep merge colors and labels
        for key in ("colors", "labels"):
            if key in user_brand:
                brand.setdefault(key, {})
                brand[key] = {**DEFAULT_BRAND.get(key, {}), **user_brand[key]}
                del user_brand[key]
        brand.update(user_brand)
    return brand

def find_logo():
    """Find the first image in branding/logo/"""
    logo_dir = os.path.join(os.path.dirname(__file__), "branding", "logo")
    for ext in ("*.png", "*.jpg", "*.jpeg", "*.svg", "*.webp"):
        files = glob.glob(os.path.join(logo_dir, ext))
        if files:
            return os.path.basename(files[0])
    return None


HTML_TEMPLATE = r"""
<!DOCTYPE html>
<html lang="{{ brand.lang }}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{{ brand.company_name }} — {{ brand.labels.editor_title }}</title>
<style>
  @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap');

  :root {
    --brand-primary: {{ brand.colors.primary }};
    --brand-primary-dark: {{ brand.colors.primary_dark }};
    --brand-primary-light: {{ brand.colors.primary_light }};
    --brand-dark: {{ brand.colors.dark }};
    --brand-bg: {{ brand.colors.bg }};
    --brand-card: {{ brand.colors.card }};
    --brand-border: {{ brand.colors.border }};
    --brand-text: {{ brand.colors.text }};
    --brand-text-muted: {{ brand.colors.text_muted }};
  }

  * { margin: 0; padding: 0; box-sizing: border-box; }

  body {
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
    background: var(--brand-bg);
    color: var(--brand-text);
    height: 100vh;
    display: flex;
    flex-direction: column;
  }

  /* ── Toolbar ── */
  .toolbar {
    display: flex;
    align-items: center;
    gap: 12px;
    padding: 10px 24px;
    background: var(--brand-card);
    border-bottom: 1px solid var(--brand-border);
    flex-shrink: 0;
    z-index: 100;
  }
  .toolbar .logo-area {
    display: flex;
    align-items: center;
    gap: 10px;
    margin-right: auto;
  }
  .toolbar .logo-area img { height: 32px; }
  .toolbar .logo-area .app-title {
    font-size: 15px;
    font-weight: 600;
    color: var(--brand-dark);
  }
  .toolbar .logo-area .app-subtitle {
    font-size: 13px;
    font-weight: 500;
    color: var(--brand-text-muted);
    letter-spacing: 0.5px;
  }

  .btn {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    padding: 7px 16px;
    border: 1px solid var(--brand-border);
    border-radius: 8px;
    background: var(--brand-card);
    color: var(--brand-text);
    font-family: inherit;
    font-size: 13px;
    font-weight: 500;
    cursor: pointer;
    transition: all 0.15s;
  }
  .btn:hover { background: var(--brand-bg); border-color: #ccc; }
  .btn svg { width: 16px; height: 16px; }

  .btn-primary {
    background: var(--brand-primary);
    color: #fff;
    border-color: var(--brand-primary);
  }
  .btn-primary:hover {
    background: var(--brand-primary-dark);
    border-color: var(--brand-primary-dark);
  }

  /* ── Editor ── */
  .editor-wrap {
    flex: 1;
    display: flex;
    flex-direction: column;
    padding: 24px;
    overflow: hidden;
  }

  #editor {
    flex: 1;
    width: 100%;
    max-width: 860px;
    margin: 0 auto;
    padding: 32px;
    border: 1px solid var(--brand-border);
    border-radius: 12px;
    background: var(--brand-card);
    font-family: 'JetBrains Mono', monospace;
    font-size: 14px;
    line-height: 1.7;
    color: var(--brand-text);
    resize: none;
    outline: none;
    tab-size: 2;
    box-shadow: 0 1px 3px rgba(0,0,0,0.04);
  }
  #editor:focus {
    border-color: var(--brand-primary);
    box-shadow: 0 0 0 3px color-mix(in srgb, var(--brand-primary) 12%, transparent);
  }

  .editor-footer {
    max-width: 860px;
    margin: 8px auto 0;
    width: 100%;
    display: flex;
    justify-content: space-between;
    font-size: 12px;
    color: var(--brand-text-muted);
  }

  /* ── Presentation Overlay ── */
  .presentation-overlay {
    display: none;
    position: fixed;
    inset: 0;
    z-index: 9999;
    background: var(--brand-bg);
    flex-direction: column;
    overflow: hidden;
  }
  .presentation-overlay.active { display: flex; }

  .pres-topbar {
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 16px 40px;
    background: var(--brand-card);
    border-bottom: 1px solid var(--brand-border);
    flex-shrink: 0;
  }
  .pres-topbar .pres-brand { display: flex; align-items: center; gap: 12px; }
  .pres-topbar img { height: 36px; }
  .pres-topbar .pres-company-name {
    font-size: 18px; font-weight: 600; color: var(--brand-dark);
  }
  .pres-topbar .tagline {
    font-size: 12px;
    font-weight: 500;
    color: var(--brand-text-muted);
    letter-spacing: 1px;
    text-transform: uppercase;
  }

  .pres-content-wrap {
    flex: 1;
    overflow-y: auto;
    display: flex;
    justify-content: center;
    padding: 48px 40px 80px;
  }
  .pres-content { max-width: 820px; width: 100%; }

  /* ── Rendered Markdown ── */
  .pres-content h1 {
    font-size: 2.4em; font-weight: 700; color: var(--brand-dark);
    margin: 0.6em 0 0.3em; padding-bottom: 0.2em;
    border-bottom: 3px solid var(--brand-primary); line-height: 1.25;
  }
  .pres-content h2 {
    font-size: 1.7em; font-weight: 600; color: var(--brand-primary-dark);
    margin: 1.2em 0 0.4em;
  }
  .pres-content h3 {
    font-size: 1.3em; font-weight: 600; color: var(--brand-dark);
    margin: 1em 0 0.3em;
  }
  .pres-content h4, .pres-content h5, .pres-content h6 {
    font-weight: 600; color: var(--brand-dark); margin: 0.8em 0 0.3em;
  }
  .pres-content p {
    font-size: 1.05em; line-height: 1.8; margin: 0.6em 0; color: var(--brand-text);
  }
  .pres-content ul, .pres-content ol { margin: 0.6em 0 0.6em 1.6em; line-height: 1.8; }
  .pres-content li { margin: 0.3em 0; }
  .pres-content li::marker { color: var(--brand-primary); }
  .pres-content blockquote {
    border-left: 4px solid var(--brand-primary);
    margin: 1em 0; padding: 12px 20px;
    background: color-mix(in srgb, var(--brand-primary) 6%, transparent);
    border-radius: 0 8px 8px 0;
    color: var(--brand-text-muted); font-style: italic;
  }
  .pres-content code {
    font-family: 'JetBrains Mono', monospace;
    background: #f0f2f5; padding: 2px 6px; border-radius: 4px; font-size: 0.9em;
  }
  .pres-content pre {
    background: #1e1e2e; color: #cdd6f4;
    padding: 20px 24px; border-radius: 10px;
    overflow-x: auto; margin: 1em 0; line-height: 1.6;
  }
  .pres-content pre code { background: none; padding: 0; color: inherit; }
  .pres-content table { width: 100%; border-collapse: collapse; margin: 1em 0; }
  .pres-content th {
    background: var(--brand-primary); color: #fff;
    padding: 10px 14px; text-align: left; font-weight: 600; font-size: 0.95em;
  }
  .pres-content td { padding: 10px 14px; border-bottom: 1px solid var(--brand-border); }
  .pres-content tr:hover td {
    background: color-mix(in srgb, var(--brand-primary) 4%, transparent);
  }
  .pres-content hr {
    border: none; height: 2px;
    background: linear-gradient(to right, var(--brand-primary), transparent);
    margin: 2em 0;
  }
  .pres-content a { color: var(--brand-primary-dark); text-decoration: underline; text-underline-offset: 2px; }
  .pres-content img { max-width: 100%; border-radius: 8px; margin: 1em 0; }
  .pres-content strong { color: var(--brand-dark); }

  .pres-footer {
    position: fixed; bottom: 0; left: 0; right: 0;
    display: flex; align-items: center; justify-content: center; gap: 8px;
    padding: 12px; background: var(--brand-card);
    border-top: 1px solid var(--brand-border);
    font-size: 12px; color: var(--brand-text-muted);
  }
  .pres-footer .dot {
    width: 4px; height: 4px; border-radius: 50%;
    background: var(--brand-primary); display: inline-block;
  }

  #fileInput { display: none; }

  .toast {
    position: fixed; bottom: 24px; left: 50%;
    transform: translateX(-50%) translateY(80px);
    background: var(--brand-dark); color: #fff;
    padding: 10px 24px; border-radius: 8px;
    font-size: 13px; font-weight: 500;
    opacity: 0; transition: all 0.3s ease;
    z-index: 99999; pointer-events: none;
  }
  .toast.show { opacity: 1; transform: translateX(-50%) translateY(0); }

  @media print {
    .pres-topbar, .pres-footer, .btn { display: none !important; }
    .pres-content-wrap { padding: 20px; }
  }
</style>
</head>
<body>

<!-- ── Toolbar ── -->
<div class="toolbar">
  <div class="logo-area">
    {% if logo_file %}<img src="/branding/logo/{{ logo_file }}" alt="{{ brand.company_name }}">{% endif %}
    {% if not logo_file %}<span class="app-title">{{ brand.company_name }}</span>{% endif %}
    <span class="app-subtitle">{{ brand.labels.editor_title }}</span>
  </div>
  <button class="btn" onclick="loadFile()" title="{{ brand.labels.open_title }}">
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M3 15v4c0 1.1.9 2 2 2h14a2 2 0 002-2v-4M17 8l-5-5-5 5M12 3v12"/></svg>
    {{ brand.labels.btn_open }}
  </button>
  <button class="btn" onclick="saveFile()" title="{{ brand.labels.save_title }}">
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M21 15v4a2 2 0 01-2 2H5a2 2 0 01-2-2v-4M7 10l5 5 5-5M12 15V3"/></svg>
    {{ brand.labels.btn_save }}
  </button>
  <button class="btn btn-primary" onclick="openPresentation()" title="{{ brand.labels.present_title }}">
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M5 3h14a2 2 0 012 2v10a2 2 0 01-2 2H5a2 2 0 01-2-2V5a2 2 0 012-2zM12 17v4M8 21h8"/></svg>
    {{ brand.labels.btn_present }}
  </button>
</div>

<!-- ── Editor ── -->
<div class="editor-wrap">
  <textarea id="editor" spellcheck="false" placeholder="{{ brand.labels.placeholder }}"></textarea>
  <div class="editor-footer">
    <span id="charCount">0 {{ brand.labels.chars }}</span>
    <span>{{ brand.labels.footer_hint }}</span>
  </div>
</div>

<!-- ── Presentation Overlay ── -->
<div class="presentation-overlay" id="presOverlay">
  <div class="pres-topbar">
    <div class="pres-brand">
      {% if logo_file %}<img src="/branding/logo/{{ logo_file }}" alt="{{ brand.company_name }}">{% endif %}
      {% if not logo_file %}<span class="pres-company-name">{{ brand.company_name }}</span>{% endif %}
    </div>
    <div style="display:flex;align-items:center;gap:16px;">
      <span class="tagline">{{ brand.tagline }}</span>
      <button class="btn" onclick="printPresentation()" title="{{ brand.labels.btn_print }}">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" style="width:16px;height:16px"><path d="M6 9V2h12v7M6 18H4a2 2 0 01-2-2v-5a2 2 0 012-2h16a2 2 0 012 2v5a2 2 0 01-2 2h-2M6 14h12v8H6z"/></svg>
        {{ brand.labels.btn_print }}
      </button>
      <button class="btn" onclick="closePresentation()">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" style="width:16px;height:16px"><path d="M18 6L6 18M6 6l12 12"/></svg>
        {{ brand.labels.btn_close }}
      </button>
    </div>
  </div>
  <div class="pres-content-wrap">
    <div class="pres-content" id="presContent"></div>
  </div>
  <div class="pres-footer">
    <span>{{ brand.company_name }}</span>
    <span class="dot"></span>
    <span>{{ brand.tagline }}</span>
  </div>
</div>

<input type="file" id="fileInput" accept=".md,.markdown,.txt" onchange="handleFileOpen(event)">
<div class="toast" id="toast"></div>

<script>
const LABELS = {{ labels_json | safe }};

function parseMd(md) {
  let html = md;
  html = html.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
  html = html.replace(/```(\w*)\n([\s\S]*?)```/g, (_, lang, code) =>
    `<pre><code class="language-${lang}">${code.trim()}</code></pre>`);
  html = html.replace(/`([^`]+)`/g, '<code>$1</code>');
  html = html.replace(/^(\|.+\|)\n(\|[\s\-:|]+\|)\n((?:\|.+\|\n?)*)/gm, (match, headerRow, sepRow, bodyRows) => {
    const headers = headerRow.split('|').filter(c => c.trim()).map(c => `<th>${c.trim()}</th>`).join('');
    const rows = bodyRows.trim().split('\n').map(row => {
      const cells = row.split('|').filter(c => c.trim()).map(c => `<td>${c.trim()}</td>`).join('');
      return `<tr>${cells}</tr>`;
    }).join('');
    return `<table><thead><tr>${headers}</tr></thead><tbody>${rows}</tbody></table>`;
  });
  html = html.replace(/^######\s+(.+)$/gm, '<h6>$1</h6>');
  html = html.replace(/^#####\s+(.+)$/gm, '<h5>$1</h5>');
  html = html.replace(/^####\s+(.+)$/gm, '<h4>$1</h4>');
  html = html.replace(/^###\s+(.+)$/gm, '<h3>$1</h3>');
  html = html.replace(/^##\s+(.+)$/gm, '<h2>$1</h2>');
  html = html.replace(/^#\s+(.+)$/gm, '<h1>$1</h1>');
  html = html.replace(/^&gt;\s+(.+)$/gm, '<blockquote>$1</blockquote>');
  html = html.replace(/^---+$/gm, '<hr>');
  html = html.replace(/\*\*\*(.+?)\*\*\*/g, '<strong><em>$1</em></strong>');
  html = html.replace(/\*\*(.+?)\*\*/g, '<strong>$1</strong>');
  html = html.replace(/\*(.+?)\*/g, '<em>$1</em>');
  html = html.replace(/__(.+?)__/g, '<strong>$1</strong>');
  html = html.replace(/_(.+?)_/g, '<em>$1</em>');
  html = html.replace(/~~(.+?)~~/g, '<del>$1</del>');
  html = html.replace(/!\[([^\]]*)\]\(([^)]+)\)/g, '<img src="$2" alt="$1">');
  html = html.replace(/\[([^\]]+)\]\(([^)]+)\)/g, '<a href="$2" target="_blank">$1</a>');
  html = html.replace(/^(\s*)[-*+]\s+(.+)$/gm, (_, indent, text) => `<li>${text}</li>`);
  html = html.replace(/((?:<li>.*<\/li>\n?)+)/g, '<ul>$1</ul>');
  html = html.replace(/^(\d+)\.\s+(.+)$/gm, '<oli>$2</oli>');
  html = html.replace(/((?:<oli>.*<\/oli>\n?)+)/g, (match) =>
    '<ol>' + match.replace(/<\/?oli>/g, t => t.replace('oli', 'li')) + '</ol>');
  const lines = html.split('\n');
  let result = [];
  for (let line of lines) {
    const t = line.trim();
    if (t.startsWith('<h') || t.startsWith('<ul') || t.startsWith('<ol') ||
        t.startsWith('<li') || t.startsWith('<table') || t.startsWith('<thead') ||
        t.startsWith('<tbody') || t.startsWith('<tr') || t.startsWith('<pre') ||
        t.startsWith('<blockquote') || t.startsWith('<hr') || t.startsWith('</')) {
      result.push(line); continue;
    }
    if (t === '') { result.push(''); continue; }
    result.push(`<p>${t}</p>`);
  }
  return result.join('\n');
}

const editor = document.getElementById('editor');
const presOverlay = document.getElementById('presOverlay');
const presContent = document.getElementById('presContent');
const charCount = document.getElementById('charCount');
const toastEl = document.getElementById('toast');
const fileInput = document.getElementById('fileInput');

editor.addEventListener('input', () => {
  const len = editor.value.length;
  const words = editor.value.trim() ? editor.value.trim().split(/\s+/).length : 0;
  charCount.textContent = `${len} ${LABELS.chars} · ${words} ${LABELS.words}`;
});

editor.addEventListener('keydown', (e) => {
  if (e.key === 'Tab') {
    e.preventDefault();
    const start = editor.selectionStart;
    editor.value = editor.value.substring(0, start) + '  ' + editor.value.substring(editor.selectionEnd);
    editor.selectionStart = editor.selectionEnd = start + 2;
  }
  if (e.key === 'Enter' && (e.ctrlKey || e.metaKey)) { e.preventDefault(); openPresentation(); }
  if (e.key === 's' && (e.ctrlKey || e.metaKey)) { e.preventDefault(); saveFile(); }
});

function openPresentation() {
  const md = editor.value;
  if (!md.trim()) { showToast(LABELS.toast_empty); return; }
  presContent.innerHTML = parseMd(md);
  presOverlay.classList.add('active');
  document.body.style.overflow = 'hidden';
}

function closePresentation() {
  presOverlay.classList.remove('active');
  document.body.style.overflow = '';
}

document.addEventListener('keydown', (e) => {
  if (e.key === 'Escape' && presOverlay.classList.contains('active')) closePresentation();
});

function saveFile() {
  const blob = new Blob([editor.value], { type: 'text/markdown' });
  const a = document.createElement('a');
  a.href = URL.createObjectURL(blob);
  a.download = 'document.md';
  a.click();
  URL.revokeObjectURL(a.href);
  showToast(LABELS.toast_saved);
}

function loadFile() { fileInput.click(); }

function handleFileOpen(e) {
  const file = e.target.files[0];
  if (!file) return;
  const reader = new FileReader();
  reader.onload = (ev) => {
    editor.value = ev.target.result;
    editor.dispatchEvent(new Event('input'));
    showToast(`${LABELS.toast_loaded} ${file.name}`);
  };
  reader.readAsText(file);
  fileInput.value = '';
}

function printPresentation() { window.print(); }

function showToast(msg) {
  toastEl.textContent = msg;
  toastEl.classList.add('show');
  setTimeout(() => toastEl.classList.remove('show'), 2200);
}

editor.dispatchEvent(new Event('input'));
</script>
</body>
</html>
"""

@app.route("/")
def index():
    brand = load_brand()
    logo = find_logo()
    labels_json = json.dumps(brand["labels"], ensure_ascii=False)
    return render_template_string(HTML_TEMPLATE, brand=brand, logo_file=logo, labels_json=labels_json)

@app.route("/branding/logo/<path:filename>")
def serve_logo(filename):
    logo_dir = os.path.join(os.path.dirname(__file__), "branding", "logo")
    return send_from_directory(logo_dir, filename)

@app.route("/static/<path:filename>")
def static_files(filename):
    return send_from_directory(app.static_folder, filename)

if __name__ == "__main__":
    brand = load_brand()
    print(f"\n  {brand['company_name']} — Markdown Editor")
    print("  → http://localhost:5000\n")
    app.run(debug=True, port=5000)

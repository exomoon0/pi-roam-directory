#!/usr/bin/env python3
"""Render the Pi Roam Directory README and category pages from data/plugins.json.

Standard library only. Deterministic and idempotent: running it twice produces
the same files.
"""

from __future__ import annotations

import argparse
import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = ROOT / "data" / "plugins.json"
CATEGORIES_DIR = ROOT / "categories"
README_PATH = ROOT / "README.md"
DOCS_DIR = ROOT / "docs"
SITE_PATH = DOCS_DIR / "index.html"

# Preserve the established category order from the original README. Categories
# not listed here are appended alphabetically so new categories still render.
CATEGORY_ORDER = [
    "Approvals, Secrets & Sign-in",
    "Sandboxes & Machines",
    "Cloud & Subscription Providers",
    "Local Models, Routers & Model Pickers",
    "Git, PRs & Code Review",
    "Editors, Terminals & Dev Tools",
    "Context, Compaction & Memory",
    "Chat Editing, Branching & Quotes",
    "Multi-Agent, Swarms & Orchestration",
    "Plans, Tasks, Skills & MCP",
    "Session Sidebar, Projects & Naming",
    "Inbox, Boards & Notifications",
    "Messaging & Collaboration",
    "Search, Web & Browsing",
    "Voice, Dictation & Media",
    "Automation & Scheduling",
    "Themes & Appearance",
    "Inline Widgets, Visuals & Canvas",
    "UI Layout, Input & Accessibility",
    "Notes, Learning & Onboarding",
    "Quotas, Limits & Cost",
    "Telemetry, Speed & Host Monitors",
    "Remote Access & Host Utilities",
    "Fun & Games",
]

VERSION_RE = re.compile(r"^(v\d+\.\d+\.\d+(?:-[0-9A-Za-z.-]+)?)\.\s*", re.S)

README_TEMPLATE = """# Pi Roam Directory

A hand-verified, categorized directory of plugins and apps for **Pi Roam**, Earendil's open-source agent workspace.

- Catalog data: [`data/plugins.json`](data/plugins.json) ({total} community Pi Roam plugins across {repo_count} public repositories and packages)
- Searchable web catalog: [exomoon0.github.io/pi-roam-directory](https://exomoon0.github.io/pi-roam-directory/)

## Contents

- [Pi Roam plugins vs Pi CLI extensions](#pi-roam-plugins-vs-pi-cli-extensions)
- [Installing a plugin](#installing-a-plugin)
- [Community Pi Roam plugins and apps](#community-pi-roam-plugins-and-apps)
- [Requirement notes worth knowing](#requirement-notes-worth-knowing)
- [Verification and freshness](#verification-and-freshness)
- [Submit a plugin](#submit-a-plugin)
- [Credits](#credits)

## Pi Roam plugins vs Pi CLI extensions

A **Pi Roam plugin** is a folder with a `plugin.json` manifest (schema `https://pi.dev/schemas/pi-roam-plugin.schema.json`; fields `name`, `version`, `title`, `description`, optional `icon` and `requires`) plus `plugin.ts` and optional `server.ts`, `worker.ts` and `web.tsx` facets. It imports only from `@earendil-works/pi-roam/v1*`. Plugin names are dot-separated; `pi.` and `earendil.` prefixes are reserved for built-ins and Earendil.

A **Pi CLI extension** (`pi.extensions`, `ExtensionAPI`, `@earendil-works/pi-coding-agent`) is a different system and does **not** load in Pi Roam. A Pi CLI extension can be wrapped by a Pi Roam plugin, as `fu5ha.web-access` does for `pi-web-access`.

## Installing a plugin

From a terminal on the Pi Roam machine:

```bash
pi-roam plugin install npm:<package>
pi-roam plugin install git:github.com/<owner>/<repo>
pi-roam plugin install <folder>
```

You can also install from the UI: **Plugins > Add plugin**, paste the source (npm name, git URL or folder path), choose **Look up**, review the plugin names, then choose **Install**. Some git installs take `--yes`. A folder source is loaded in place; edit it and choose **Apply** on the Plugins page to reload. To remove a source, open it under Plugins and remove it. Review code before installing because plugins run on the Pi host.

## Community Pi Roam plugins and apps

{total} verified community plugins across {repo_count} repositories and packages, grouped by category. Every row is backed by a real `plugin.json` manifest in the linked public repository; the full description, requirements, manifest path and verification source are in [`data/plugins.json`](data/plugins.json). Versions come from each `plugin.json`.

Each category has its own page with the A–Z plugin table:

| Category | Plugins | Browse |
|---|---:|---|
{category_rows}

## Requirement notes worth knowing

- **Monorepo and subfolder installs:** Some repositories bundle multiple plugins or require installing a specific subfolder or local checkout path rather than the repo root; follow the exact install command listed for each plugin.
- **External accounts, keys, and local runtimes:** Many plugins require third-party accounts, API keys, OAuth apps, local CLIs, cloud credentials, or specific OS/hardware support on the Pi host.
- **Plugin-specific details:** Check each plugin's `notes` on its category page or the web catalog for version pins, required companion plugins, build steps, and caveats before installing.

## Verification and freshness

- **Manifest verification:** Every plugin listed in this directory has a verified `plugin.json` manifest in its linked public GitHub repository (official built-in `pi.*` plugins, test fixtures, and `.claude-plugin`/`.codex-plugin`/`.grok-plugin` manifests are excluded).
- **Sorting:** Categories are sorted alphabetically (A–Z) by plugin name inside each category.

## Submit a plugin

Submissions are welcome. A pull request should add one plugin (or one monorepo with per-plugin rows) to [`data/plugins.json`](data/plugins.json), then run:

```bash
python3 scripts/render_docs.py
```

This deterministically regenerates `README.md`, `categories/<slug>.md`, and `docs/index.html` from `data/plugins.json`; commit the updated JSON and generated docs together. Run `python3 scripts/render_docs.py --check` to verify generated outputs match `data/plugins.json` offline.

Requirements:

- The repository must contain a real Pi Roam plugin: `plugin.json` at the root or a clearly documented plugin folder, plus `plugin.ts` (or app/server/web facets) importing from `@earendil-works/pi-roam/v1*`.
- Include a public repository URL and a working install command (`pi-roam plugin install npm:...`, `git:...` or a documented folder path).
- Provide a short English description plus any account, service, OS or companion-app requirements.
- Pi CLI extensions, Roam Research plugins and unrelated "roam" projects should not be submitted here.
- Use one category from the list in `data/plugins.json` and keep fields in the existing schema: `id, name, scope, category, description, repo_url, demo_url, install_cmd, author_name, author_github, verified_source, notes`.

Steps: fork this repository, add the JSON entry to `data/plugins.json`, run `python3 scripts/render_docs.py`, verify links and install commands, then open a pull request (the repo includes `.github/PULL_REQUEST_TEMPLATE.md`).

## Credits

All plugin authors retain credit for their work; their names and repository links appear in each category table.
"""


def slugify(category: str) -> str:
    """Lowercase kebab-case slug, using 'and' for '&'."""
    text = category.replace("&", " and ")
    text = re.sub(r"[^0-9A-Za-z]+", "-", text).strip("-").lower()
    return re.sub(r"-+", "-", text)


def cell(value: str | None) -> str:
    """Escape a value for a single Markdown table cell."""
    text = (value or "").replace("\r", " ").replace("\n", " ")
    return text.replace("|", "\\|").strip()


def extract_version_and_notes(notes: str | None) -> tuple[str, str]:
    notes = (notes or "").strip()
    match = VERSION_RE.match(notes)
    if match:
        return match.group(1), notes[match.end():].strip()
    return "", notes


def render_row(plugin: dict) -> str:
    name = cell(plugin.get("name"))
    plugin_id = cell(plugin.get("id"))
    repo_url = (plugin.get("repo_url") or "").strip()
    version, _notes = extract_version_and_notes(plugin.get("notes"))
    version_html = f"`{plugin_id}`<br>{cell(version)}" if version else f"`{plugin_id}`"
    plugin_cell = f"**[{name}]({repo_url})** {version_html}"
    description = cell(plugin.get("description"))
    author_name = cell(plugin.get("author_name"))
    author_github = (plugin.get("author_github") or "").strip()
    if author_github:
        author_cell = f"[{author_name}]({author_github})"
    else:
        author_cell = author_name
    install_cmd = cell(plugin.get("install_cmd")).replace("`", "\\`")
    install_cell = f"`{install_cmd}`"
    links = [f"[GitHub]({repo_url})"]
    demo_url = (plugin.get("demo_url") or "").strip()
    if demo_url:
        links.append(f"[Demo]({demo_url})")
    links_cell = " · ".join(links)
    return (
        f"| {plugin_cell} | {description} | {author_cell} | "
        f"{install_cell} | {links_cell} |"
    )


def ordered_categories(categories: list[str], counts: dict[str, int]) -> list[str]:
    known = [c for c in CATEGORY_ORDER if c in counts]
    extra = sorted((c for c in categories if c not in known), key=str.lower)
    return known + extra


def render_category(category: str, plugins: list[dict]) -> str:
    sorted_plugins = sorted(
        plugins, key=lambda p: ((p.get("name") or "").lower(), (p.get("id") or "").lower())
    )
    lines = [
        "← [Back to Pi Roam Directory](../README.md)",
        "",
        f"# {category}",
        "",
        f"_{len(sorted_plugins)} plugins_",
        "",
        "| Plugin | What it does | Author | Install | Links |",
        "|---|---|---|---|---|",
    ]
    lines.extend(render_row(p) for p in sorted_plugins)
    return "\n".join(lines) + "\n"


def render_site(plugins: list[dict], ordered_cats: list[str], counts: dict[str, int], repo_count: int) -> str:
    """Render a zero-CDN, self-contained searchable static catalog page."""
    records = []
    for p in sorted(
        plugins,
        key=lambda x: ((x.get("name") or "").lower(), (x.get("id") or "").lower()),
    ):
        version, _notes = extract_version_and_notes(p.get("notes"))
        records.append(
            {
                "id": p.get("id") or "",
                "name": p.get("name") or "",
                "category": p.get("category") or "",
                "description": p.get("description") or "",
                "version": version,
                "author": p.get("author_name") or "",
                "author_url": p.get("author_github") or "",
                "repo": p.get("repo_url") or "",
                "demo": p.get("demo_url") or "",
                "install": p.get("install_cmd") or "",
            }
        )

    payload = {
        "total": len(records),
        "repos": repo_count,
        "categories": [{"name": c, "count": counts[c]} for c in ordered_cats],
        "plugins": records,
    }
    # Escape '<', '>', '&', and line separators so inline JSON cannot break out of <script>
    json_blob = (
        json.dumps(payload, ensure_ascii=False, separators=(",", ":"))
        .replace("<", "\\u003c")
        .replace(">", "\\u003e")
        .replace("&", "\\u0026")
        .replace("\u2028", "\\u2028")
        .replace("\u2029", "\\u2029")
    )

    title = html.escape("Pi Roam Directory")
    total_str = str(len(records))
    repo_str = str(repo_count)
    cat_str = str(len(ordered_cats))

    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="Searchable catalog of {total_str} verified community Pi Roam plugins across {cat_str} categories.">
<style>
:root {{
  --bg: #f6f7f9;
  --surface: #ffffff;
  --surface-alt: #eef1f5;
  --border: #d8dee6;
  --text: #161b22;
  --muted: #57606a;
  --accent: #0969da;
  --accent-bg: #dbeafe;
  --code-bg: #f0f3f7;
  --ok: #1a7f37;
}}
@media (prefers-color-scheme: dark) {{
  :root {{
    --bg: #0d1117;
    --surface: #161b22;
    --surface-alt: #21262d;
    --border: #30363d;
    --text: #e6edf3;
    --muted: #8b949e;
    --accent: #58a6ff;
    --accent-bg: #1f334d;
    --code-bg: #0b0f14;
    --ok: #3fb950;
  }}
}}
* {{ box-sizing: border-box; }}
body {{
  margin: 0;
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
  background: var(--bg);
  color: var(--text);
  line-height: 1.45;
}}
a {{ color: var(--accent); text-decoration: none; }}
a:hover {{ text-decoration: underline; }}
.wrap {{ max-width: 1220px; margin: 0 auto; padding: 24px 20px 64px; }}
header {{
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  align-items: flex-end;
  gap: 16px;
  padding-bottom: 18px;
  border-bottom: 1px solid var(--border);
}}
header h1 {{ margin: 0 0 4px; font-size: 1.85rem; letter-spacing: -0.02em; }}
.sub {{ margin: 0; color: var(--muted); font-size: 0.95rem; }}
.top-links {{ display: flex; gap: 12px; flex-wrap: wrap; font-size: 0.9rem; }}
.controls {{
  margin: 20px 0 14px;
  display: flex;
  flex-wrap: wrap;
  gap: 12px;
  align-items: center;
}}
#search {{
  flex: 1 1 320px;
  padding: 10px 14px;
  font-size: 0.98rem;
  background: var(--surface);
  color: var(--text);
  border: 1px solid var(--border);
  border-radius: 8px;
  outline: none;
}}
#search:focus {{ border-color: var(--accent); box-shadow: 0 0 0 2px var(--accent-bg); }}
#count {{ color: var(--muted); font-size: 0.9rem; white-space: nowrap; }}
.pills {{
  display: flex;
  flex-wrap: wrap;
  gap: 6px;
  margin-bottom: 20px;
}}
.pill {{
  appearance: none;
  border: 1px solid var(--border);
  background: var(--surface);
  color: var(--text);
  border-radius: 999px;
  padding: 5px 11px;
  font-size: 0.8rem;
  cursor: pointer;
}}
.pill:hover {{ background: var(--surface-alt); }}
.pill.active {{
  background: var(--accent);
  color: #ffffff;
  border-color: var(--accent);
}}
.pill .n {{ opacity: 0.72; margin-left: 4px; font-variant-numeric: tabular-nums; }}
.grid {{
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(330px, 1fr));
  gap: 14px;
}}
.card {{
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: 10px;
  padding: 14px 16px;
  display: flex;
  flex-direction: column;
  gap: 8px;
}}
.card-head {{
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  gap: 8px;
}}
.card-title {{ font-weight: 600; font-size: 1rem; margin: 0; }}
.meta-row {{
  display: flex;
  flex-wrap: wrap;
  gap: 6px;
  align-items: center;
  font-size: 0.78rem;
  color: var(--muted);
}}
.badge {{
  background: var(--surface-alt);
  border: 1px solid var(--border);
  border-radius: 5px;
  padding: 1px 6px;
  font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
  font-size: 0.74rem;
  color: var(--text);
}}
.cat-tag {{
  background: var(--accent-bg);
  color: var(--accent);
  border-radius: 5px;
  padding: 1px 7px;
  font-size: 0.74rem;
  font-weight: 500;
}}
.desc {{ margin: 0; font-size: 0.88rem; color: var(--text); flex: 1 1 auto; }}
.install {{
  display: flex;
  align-items: center;
  gap: 6px;
  background: var(--code-bg);
  border: 1px solid var(--border);
  border-radius: 6px;
  padding: 6px 8px;
}}
.install code {{
  flex: 1 1 auto;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
  font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
  font-size: 0.76rem;
}}
.copy-btn {{
  flex: 0 0 auto;
  border: 1px solid var(--border);
  background: var(--surface);
  color: var(--text);
  border-radius: 5px;
  padding: 3px 8px;
  font-size: 0.74rem;
  cursor: pointer;
}}
.copy-btn:hover {{ background: var(--surface-alt); }}
.copy-btn.copied {{ border-color: var(--ok); color: var(--ok); }}
.card-foot {{
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 8px;
  font-size: 0.8rem;
  color: var(--muted);
}}
.links {{ display: flex; gap: 10px; }}
.more-wrap {{ text-align: center; margin-top: 24px; }}
#show-more {{
  border: 1px solid var(--border);
  background: var(--surface);
  color: var(--text);
  border-radius: 8px;
  padding: 9px 18px;
  font-size: 0.9rem;
  cursor: pointer;
}}
#show-more:hover {{ background: var(--surface-alt); }}
footer {{
  margin-top: 28px;
  font-size: 0.82rem;
  color: var(--muted);
  text-align: center;
}}
</style>
</head>
<body>
<div class="wrap">
  <header>
    <div>
      <h1>Pi Roam Directory</h1>
      <p class="sub">{total_str} verified community plugins across {repo_str} repositories and {cat_str} categories.</p>
    </div>
    <nav class="top-links">
      <a href="https://github.com/exomoon0/pi-roam-directory">GitHub</a>
      <a href="https://github.com/exomoon0/pi-roam-directory/blob/main/data/plugins.json">plugins.json</a>
    </nav>
  </header>

  <div class="controls">
    <input id="search" type="search" placeholder="Search by name, plugin id, description, or author..." autocomplete="off" spellcheck="false">
    <span id="count"></span>
  </div>

  <div id="pills" class="pills" role="group" aria-label="Filter by category"></div>

  <main id="grid" class="grid"></main>
  <div class="more-wrap">
    <button id="show-more" type="button" hidden>Show more</button>
  </div>

  <footer>
    Generated deterministically from <code>data/plugins.json</code>. Review plugin source code before installing.
  </footer>
</div>

<script id="catalog-data" type="application/json">{json_blob}</script>
<script>
(() => {{
  const data = JSON.parse(document.getElementById("catalog-data").textContent);
  const allPlugins = data.plugins;
  const searchEl = document.getElementById("search");
  const pillsEl = document.getElementById("pills");
  const gridEl = document.getElementById("grid");
  const countEl = document.getElementById("count");
  const moreBtn = document.getElementById("show-more");

  const PAGE = 120;
  let activeCategory = "";
  let query = "";
  let visible = PAGE;
  let filtered = allPlugins;

  function makeEl(tag, cls, text) {{
    const el = document.createElement(tag);
    if (cls) el.className = cls;
    if (text !== undefined) el.textContent = text;
    return el;
  }}

  function renderPills() {{
    pillsEl.textContent = "";
    const allBtn = makeEl("button", "pill" + (activeCategory === "" ? " active" : ""));
    allBtn.type = "button";
    allBtn.append(document.createTextNode("All"), makeEl("span", "n", String(data.total)));
    allBtn.addEventListener("click", () => {{
      activeCategory = "";
      visible = PAGE;
      renderPills();
      applyFilter();
    }});
    pillsEl.append(allBtn);

    for (const c of data.categories) {{
      const btn = makeEl("button", "pill" + (activeCategory === c.name ? " active" : ""));
      btn.type = "button";
      btn.append(document.createTextNode(c.name), makeEl("span", "n", String(c.count)));
      btn.addEventListener("click", () => {{
        activeCategory = activeCategory === c.name ? "" : c.name;
        visible = PAGE;
        renderPills();
        applyFilter();
      }});
      pillsEl.append(btn);
    }}
  }}

  function buildCard(p) {{
    const card = makeEl("article", "card");

    const head = makeEl("div", "card-head");
    const title = makeEl("h3", "card-title");
    const tLink = makeEl("a", "", p.name);
    tLink.href = p.repo;
    tLink.target = "_blank";
    tLink.rel = "noopener noreferrer";
    title.append(tLink);
    head.append(title);
    if (p.version) head.append(makeEl("span", "badge", p.version));
    card.append(head);

    const meta = makeEl("div", "meta-row");
    meta.append(makeEl("span", "badge", p.id));
    meta.append(makeEl("span", "cat-tag", p.category));
    card.append(meta);

    card.append(makeEl("p", "desc", p.description));

    if (p.install) {{
      const inst = makeEl("div", "install");
      const code = makeEl("code", "", p.install);
      code.title = p.install;
      const btn = makeEl("button", "copy-btn", "Copy");
      btn.type = "button";
      btn.addEventListener("click", () => {{
        if (navigator.clipboard && navigator.clipboard.writeText) {{
          navigator.clipboard.writeText(p.install).catch(() => {{}});
        }}
        btn.textContent = "Copied";
        btn.classList.add("copied");
        setTimeout(() => {{
          btn.textContent = "Copy";
          btn.classList.remove("copied");
        }}, 1400);
      }});
      inst.append(code, btn);
      card.append(inst);
    }}

    const foot = makeEl("div", "card-foot");
    if (p.author_url) {{
      const a = makeEl("a", "", p.author);
      a.href = p.author_url;
      a.target = "_blank";
      a.rel = "noopener noreferrer";
      foot.append(a);
    }} else {{
      foot.append(makeEl("span", "", p.author));
    }}

    const links = makeEl("div", "links");
    const gh = makeEl("a", "", "GitHub");
    gh.href = p.repo;
    gh.target = "_blank";
    gh.rel = "noopener noreferrer";
    links.append(gh);
    if (p.demo) {{
      const dm = makeEl("a", "", "Demo");
      dm.href = p.demo;
      dm.target = "_blank";
      dm.rel = "noopener noreferrer";
      links.append(dm);
    }}
    foot.append(links);
    card.append(foot);

    return card;
  }}

  function renderGrid() {{
    gridEl.textContent = "";
    const slice = filtered.slice(0, visible);
    const frag = document.createDocumentFragment();
    for (const p of slice) frag.append(buildCard(p));
    gridEl.append(frag);

    countEl.textContent = filtered.length === data.total
      ? `${{data.total}} plugins`
      : `${{filtered.length}} of ${{data.total}} plugins`;

    const remaining = filtered.length - slice.length;
    if (remaining > 0) {{
      moreBtn.hidden = false;
      moreBtn.textContent = `Show more (${{remaining}} remaining)`;
    }} else {{
      moreBtn.hidden = true;
    }}
  }}

  function applyFilter() {{
    const q = query.trim().toLowerCase();
    filtered = allPlugins.filter((p) => {{
      if (activeCategory && p.category !== activeCategory) return false;
      if (!q) return true;
      return (
        p.name.toLowerCase().includes(q) ||
        p.id.toLowerCase().includes(q) ||
        p.description.toLowerCase().includes(q) ||
        p.author.toLowerCase().includes(q) ||
        p.category.toLowerCase().includes(q)
      );
    }});
    renderGrid();
  }}

  searchEl.addEventListener("input", () => {{
    query = searchEl.value;
    visible = PAGE;
    applyFilter();
  }});

  moreBtn.addEventListener("click", () => {{
    visible += PAGE;
    renderGrid();
  }});

  renderPills();
  renderGrid();
}})();
</script>
</body>
</html>
"""


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check",
        action="store_true",
        help="Verify generated files match data/plugins.json without writing.",
    )
    args = parser.parse_args()

    plugins = json.loads(DATA_PATH.read_text(encoding="utf-8"))

    categories: list[str] = []
    grouped: dict[str, list[dict]] = {}
    for plugin in plugins:
        category = plugin["category"]
        if category not in grouped:
            categories.append(category)
            grouped[category] = []
        grouped[category].append(plugin)

    slugs: dict[str, str] = {}
    for category in categories:
        slug = slugify(category)
        if slug in slugs.values():
            raise SystemExit(f"Duplicate category slug: {slug}")
        slugs[category] = slug

    ordered = ordered_categories(categories, {c: len(grouped[c]) for c in categories})
    repo_count = len({
        re.sub(r"/(tree|blob)/.*$", "", str(p.get("repo_url", "")).rstrip("/")).lower()
        for p in plugins
        if p.get("repo_url")
    })
    category_rows = []
    for category in ordered:
        slug = slugs[category]
        count = len(grouped[category])
        category_rows.append(
            f"| {cell(category)} | {count} | [{slug}.md](categories/{slug}.md) |"
        )

    expected_outputs: dict[Path, str] = {
        README_PATH: README_TEMPLATE.format(
            total=len(plugins),
            repo_count=repo_count,
            category_rows="\n".join(category_rows),
        ),
        SITE_PATH: render_site(
            plugins,
            ordered,
            {c: len(grouped[c]) for c in categories},
            repo_count,
        ),
    }
    for category in categories:
        expected_outputs[CATEGORIES_DIR / f"{slugs[category]}.md"] = render_category(
            category, grouped[category]
        )

    expected_cat_files = {f"{slugs[c]}.md" for c in categories}

    if args.check:
        stale = []
        if CATEGORIES_DIR.exists():
            for existing in sorted(CATEGORIES_DIR.glob("*.md")):
                if existing.name not in expected_cat_files:
                    stale.append(str(existing.relative_to(ROOT)))
        for path, expected in sorted(expected_outputs.items()):
            if not path.exists() or path.read_text(encoding="utf-8") != expected:
                stale.append(str(path.relative_to(ROOT)))
        if stale:
            raise SystemExit(
                "Generated docs are out of date:\n" + "\n".join(f"  - {s}" for s in stale)
            )
        print(
            f"OK: {len(plugins)} plugins, {len(categories)} categories, "
            f"{len(expected_outputs)} generated files up to date."
        )
        return

    CATEGORIES_DIR.mkdir(parents=True, exist_ok=True)
    DOCS_DIR.mkdir(parents=True, exist_ok=True)

    for existing in CATEGORIES_DIR.glob("*.md"):
        if existing.name not in expected_cat_files:
            existing.unlink()

    for path, content in expected_outputs.items():
        path.write_text(content, encoding="utf-8")


if __name__ == "__main__":
    main()

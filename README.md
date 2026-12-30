# Pi Roam Directory

A hand-verified, categorized directory of plugins and apps for **Pi Roam**, Earendil's open-source agent workspace.

- Catalog data: [`data/plugins.json`](data/plugins.json) (1915 community Pi Roam plugins across 849 public repositories and packages)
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

1915 verified community plugins across 849 repositories and packages, grouped by category. Every row is backed by a real `plugin.json` manifest in the linked public repository; the full description, requirements, manifest path and verification source are in [`data/plugins.json`](data/plugins.json). Versions come from each `plugin.json`.

Each category has its own page with the A–Z plugin table:

| Category | Plugins | Browse |
|---|---:|---|
| Approvals, Secrets & Sign-in | 88 | [approvals-secrets-and-sign-in.md](categories/approvals-secrets-and-sign-in.md) |
| Sandboxes & Machines | 51 | [sandboxes-and-machines.md](categories/sandboxes-and-machines.md) |
| Cloud & Subscription Providers | 78 | [cloud-and-subscription-providers.md](categories/cloud-and-subscription-providers.md) |
| Local Models, Routers & Model Pickers | 58 | [local-models-routers-and-model-pickers.md](categories/local-models-routers-and-model-pickers.md) |
| Git, PRs & Code Review | 108 | [git-prs-and-code-review.md](categories/git-prs-and-code-review.md) |
| Editors, Terminals & Dev Tools | 207 | [editors-terminals-and-dev-tools.md](categories/editors-terminals-and-dev-tools.md) |
| Context, Compaction & Memory | 72 | [context-compaction-and-memory.md](categories/context-compaction-and-memory.md) |
| Chat Editing, Branching & Quotes | 85 | [chat-editing-branching-and-quotes.md](categories/chat-editing-branching-and-quotes.md) |
| Multi-Agent, Swarms & Orchestration | 95 | [multi-agent-swarms-and-orchestration.md](categories/multi-agent-swarms-and-orchestration.md) |
| Plans, Tasks, Skills & MCP | 63 | [plans-tasks-skills-and-mcp.md](categories/plans-tasks-skills-and-mcp.md) |
| Session Sidebar, Projects & Naming | 126 | [session-sidebar-projects-and-naming.md](categories/session-sidebar-projects-and-naming.md) |
| Inbox, Boards & Notifications | 58 | [inbox-boards-and-notifications.md](categories/inbox-boards-and-notifications.md) |
| Messaging & Collaboration | 81 | [messaging-and-collaboration.md](categories/messaging-and-collaboration.md) |
| Search, Web & Browsing | 78 | [search-web-and-browsing.md](categories/search-web-and-browsing.md) |
| Voice, Dictation & Media | 97 | [voice-dictation-and-media.md](categories/voice-dictation-and-media.md) |
| Automation & Scheduling | 52 | [automation-and-scheduling.md](categories/automation-and-scheduling.md) |
| Themes & Appearance | 106 | [themes-and-appearance.md](categories/themes-and-appearance.md) |
| Inline Widgets, Visuals & Canvas | 51 | [inline-widgets-visuals-and-canvas.md](categories/inline-widgets-visuals-and-canvas.md) |
| UI Layout, Input & Accessibility | 53 | [ui-layout-input-and-accessibility.md](categories/ui-layout-input-and-accessibility.md) |
| Notes, Learning & Onboarding | 72 | [notes-learning-and-onboarding.md](categories/notes-learning-and-onboarding.md) |
| Quotas, Limits & Cost | 78 | [quotas-limits-and-cost.md](categories/quotas-limits-and-cost.md) |
| Telemetry, Speed & Host Monitors | 52 | [telemetry-speed-and-host-monitors.md](categories/telemetry-speed-and-host-monitors.md) |
| Remote Access & Host Utilities | 95 | [remote-access-and-host-utilities.md](categories/remote-access-and-host-utilities.md) |
| Fun & Games | 11 | [fun-and-games.md](categories/fun-and-games.md) |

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

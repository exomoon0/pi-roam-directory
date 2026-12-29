# Pi Roam Directory

A hand-verified, categorized directory of plugins and apps for **Pi Roam**, Earendil's open-source agent workspace.

- Catalog data: [`data/plugins.json`](data/plugins.json) (1347 community Pi Roam plugins across 570 public repositories and packages)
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

1347 verified community plugins across 570 repositories and packages, grouped by category. Every row is backed by a real `plugin.json` manifest in the linked public repository; the full description, requirements, manifest path and verification source are in [`data/plugins.json`](data/plugins.json). Versions come from each `plugin.json`.

Each category has its own page with the A–Z plugin table:

| Category | Plugins | Browse |
|---|---:|---|
| Approvals, Secrets & Sign-in | 56 | [approvals-secrets-and-sign-in.md](categories/approvals-secrets-and-sign-in.md) |
| Sandboxes & Machines | 38 | [sandboxes-and-machines.md](categories/sandboxes-and-machines.md) |
| Cloud & Subscription Providers | 54 | [cloud-and-subscription-providers.md](categories/cloud-and-subscription-providers.md) |
| Local Models, Routers & Model Pickers | 50 | [local-models-routers-and-model-pickers.md](categories/local-models-routers-and-model-pickers.md) |
| Git, PRs & Code Review | 70 | [git-prs-and-code-review.md](categories/git-prs-and-code-review.md) |
| Editors, Terminals & Dev Tools | 79 | [editors-terminals-and-dev-tools.md](categories/editors-terminals-and-dev-tools.md) |
| Context, Compaction & Memory | 52 | [context-compaction-and-memory.md](categories/context-compaction-and-memory.md) |
| Chat Editing, Branching & Quotes | 69 | [chat-editing-branching-and-quotes.md](categories/chat-editing-branching-and-quotes.md) |
| Multi-Agent, Swarms & Orchestration | 63 | [multi-agent-swarms-and-orchestration.md](categories/multi-agent-swarms-and-orchestration.md) |
| Plans, Tasks, Skills & MCP | 49 | [plans-tasks-skills-and-mcp.md](categories/plans-tasks-skills-and-mcp.md) |
| Session Sidebar, Projects & Naming | 106 | [session-sidebar-projects-and-naming.md](categories/session-sidebar-projects-and-naming.md) |
| Inbox, Boards & Notifications | 36 | [inbox-boards-and-notifications.md](categories/inbox-boards-and-notifications.md) |
| Messaging & Collaboration | 64 | [messaging-and-collaboration.md](categories/messaging-and-collaboration.md) |
| Search, Web & Browsing | 62 | [search-web-and-browsing.md](categories/search-web-and-browsing.md) |
| Voice, Dictation & Media | 71 | [voice-dictation-and-media.md](categories/voice-dictation-and-media.md) |
| Automation & Scheduling | 37 | [automation-and-scheduling.md](categories/automation-and-scheduling.md) |
| Themes & Appearance | 78 | [themes-and-appearance.md](categories/themes-and-appearance.md) |
| Inline Widgets, Visuals & Canvas | 33 | [inline-widgets-visuals-and-canvas.md](categories/inline-widgets-visuals-and-canvas.md) |
| UI Layout, Input & Accessibility | 49 | [ui-layout-input-and-accessibility.md](categories/ui-layout-input-and-accessibility.md) |
| Notes, Learning & Onboarding | 65 | [notes-learning-and-onboarding.md](categories/notes-learning-and-onboarding.md) |
| Quotas, Limits & Cost | 61 | [quotas-limits-and-cost.md](categories/quotas-limits-and-cost.md) |
| Telemetry, Speed & Host Monitors | 40 | [telemetry-speed-and-host-monitors.md](categories/telemetry-speed-and-host-monitors.md) |
| Remote Access & Host Utilities | 58 | [remote-access-and-host-utilities.md](categories/remote-access-and-host-utilities.md) |
| Fun & Games | 7 | [fun-and-games.md](categories/fun-and-games.md) |

## Requirement notes worth knowing

- **Monorepos and folder installs:** `thelaggingway/pi-roam-plugins`, `PepijnSenders/pi-roam-plugins`, `haytham818/pi-roam-plugins`, `xingkaixin/pi-roam-plugins` and `henn1001/pi-roam-stuff` install as one source and expose several plugins (disable individually under Plugins). `luongnv89/pi-roam-plugins` installs both Own server and Statusline together; `claudejaune/OmaRoam` installs both OmaPixel and OmaThemes. `narumiruna/pi-roam-plugins` is an npm workspace: run `npm ci` at the repo root, then install each `packages/<name>` folder separately (Node.js 26.15.1+). `IliaFF/my_pi_roam`, `Sawyer-Powell/systems`, `forge-z/pi-roam-apps`, `jan-bures/pi-roam-plugins`, `jal-co/pi-radius-experiments`, `thehumanworks/pi-roam-plugins`, `nickolaj-jepsen/agents`, `thurstonsand/ansiblonomicon`, `no-phux/phux`, `justmytwospence/pifi`, `ram4-dev/pi-roam-mobile`, `rolandkakonyi/pi-roam-notifications`, `sotte/pi-roam-quote-selection`, `moor84/pi-roam-linear`, `rolandkakonyi/pi-roam-remote-sessions`, `rolandkakonyi/pi-roam-device-link` and `tavon-ai/pi-remote-session` require installing a specific subfolder or a local checkout path; commands with `<checkout>`, `"$PWD"` or `./` assume a clone on the Pi host. For `jbly-dev/pi-roam-plugins`, install only the `fast/` folder for Fast; Git workspaces must first be verified and staged with `workspaces/stage.mjs` and installed from that staged path, never the repository root.
- **Personal configuration repositories:** `jalaxy33/pi-roam-dotfiles`, `thurstonsand/ansiblonomicon`, `Sawyer-Powell/systems`, `nickolaj-jepsen/agents`, `jal-co/pi-radius-experiments` and `jan-bures/pi-roam-plugins` are maintained for their authors' own setups. They contain real manifests and are listed for reference, but read the code before installing.
- **Sign-in and external accounts:** `atlas.github` needs `gh` installed and signed in on every machine a session uses. `atlas.connectors` needs your own Slack/Google OAuth apps. `fireproof.oidc` needs an OIDC provider plus public HTTPS and `pi-roam config check`. `badlogic.discord` needs a Discord bot application; `forge.telegram` needs a Telegram bot; `phux.mail` needs phux 0.181+; `roberto.google.subscription` needs the Pi CLI on the same machine. `local.linear` needs a Pi owner account and a read-only Linear personal API key. `rolandk.devicelink` requires `pi.sign-in`. `nstfn.quota` reads quota data from local Codex, Claude Code and Antigravity CLIs on the Pi server rather than calling a billing API. `montimage.own-server` needs Tailscale or an SSH tunnel and no Radius account.
- **Speech and voice services:** `badlogic.voice` and `demo.gamelab` need a running speech service (Earendil's `sts-server` is referenced by the READMEs). `sawyer.voice` uses `pi-codex-voice`. `andornaut.whisper-dictation` needs a Wyoming Faster Whisper server. `atlas.voice` uses browser speech recognition. `roamdictation.local` needs T3 Code's speech runtime plus the Qwen3 ASR 0.6B Q8_0 model on the Pi server under the same OS account, and microphone access over HTTPS or localhost.
- **Sandboxes and cloud machines:** `cubicle.boxes` (Cubicle account), `codewire.environments` (Codewire `cw` CLI signed in/configured), `flydotio.sprites` (Fly.io Sprites credentials), `tuist.sandboxes` (Tuist sign-in, bills while running, needs Pi Roam 1.11+), `badlogic.gondolin` (local Gondolin micro-VM), `yorha.bunker` (SSH hosts via `pi.ssh`). `prinova.cua` is Windows-only desktop automation with per-app approvals. `roam.workspaces` needs local POSIX storage, Git worktrees, `/bin/sh`, Node 26.15.1+ and npm on the Pi server.
- **Models and remote access requirements:** `roam.fast` only applies to built-in OpenAI and OpenAI Codex responses on selected GPT models; Fast and Ultra Fast are paid service tiers and eligibility is not guaranteed. `rolandkakonyi.remotes` needs Pi Roam 1.10 or 1.11 on both Pis, the same plugin revision on each, a trusted HTTPS origin reachable from the local Pi, and a one-time pairing code. `tavon.remote-session` is an early pilot: the local Pi CLI and bundled Roam worker plugin must be updated together, and you should not prompt from Roam while the CLI is actively writing. `railway.public-domain` comes inside an unofficial Railway/Docker template that is not made or endorsed by Earendil; it uses a one-time owner sign-in link that works for 10 minutes.
- **OS-specific and companion apps:** `rolandk.notifications` is macOS-only and requires `./macos/install.sh` before adding the `plugin` folder. `ram4.mobile` is the server plugin for the companion iOS/Android client in the same repo. `clickpm.odin` bridges to the separate native Pi Roam Remastered shell and needs a build with submodules. `rolandkakonyi.browser` needs Chromium installed via Playwright.
- **Install string caveats from source READMEs:** `rolandkakonyi/pi-roam-browser` still tells users to add `git:github.com/rolandkakonyi/pi-browser@main` although the repository is `pi-roam-browser`; the catalog uses the repository name and flags the discrepancy. `badlogic/pi-build-your-pi` is marked a prototype and is installed by placing the folder in a Pi plugin folder. `badlogic/pi-gamelab` originated in Mario Zechner's personal plugin root. `nicabarnimble/pi-roam-datastar` is a developer example loaded manually and opened under `/x/nicabar.datastar/...`. `posvdm.web-search` is published on npm as `pi-roam-web-search` and returns an error when the current model provider has no built-in search tool. `narumiruna.*` manifests are still versioned `0.0.0`. `moor84/pi-roam-linear` is installed in place with `pi-roam plugin install "$PWD"` from inside the clone.
- **Prototypes and samples:** `demo.build`, `nicabar.datastar`, `nicabar.otel`, `jalco.ask`, `jalco.pierre`, `cliproxyapi` (from personal dotfiles) and the early pilots `tavon.remote-session`, `local.linear` and `narumiruna.*` are early, experimental or example-grade plugins rather than polished products.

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

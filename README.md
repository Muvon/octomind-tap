# Octomind Tap

> An open-source AI agent library for your terminal. Run any agent with one command: its prompt, tools and install scripts come with it.

This is the community AI agent registry, called a tap, for [Octomind](https://github.com/muvon/octomind), an AI agent runtime for the command line. It holds **36 agents**, 392 skills, 33 ready-made workflows and 160+ dependency scripts. They are TOML, Markdown and shell files that Octomind reads when you start an agent.

```bash
octomind run                   # the global assistant
octomind run developer         # the developer agent: bugs, features, tests, specs, reviews
octomind run doctor            # the doctor agent: cited answers to health questions
```

Browse the catalog: [octomind.run/tap](https://octomind.run/tap/)

The diagram shows who takes a request, what an agent is made of, and when skills load.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/how-it-works-dark.svg">
  <img src="assets/how-it-works-light.svg" width="100%" alt="How the tap works. Who takes the request: octomind run with no agent starts the global assistant; octomind run developer starts the developer agent. What one agent is made of: a manifest file with a prompt and a list of capabilities; each capability is resolved to a provider, which starts tool servers and runs install scripts before the session. Loaded on demand: a skill loads when its rules match, adds instructions to the running session and can switch on more capabilities.">
</picture>

---

## Table of Contents

- [Quick Start](#quick-start)
- [Agents, Skills, and Delegation](#agents-skills-and-delegation)
- [What's in the Registry](#whats-in-the-registry)
- [Agent Names](#agent-names)
- [Capability System](#capability-system)
- [Workflows](#workflows)
- [Skills](#skills)
- [Dependency Scripts](#dependency-scripts)
- [Repository Layout](#repository-layout)
- [Contributing](#contributing)
- [License](#license)

---

## Quick Start

You only need the `octomind` binary. This tap is its default registry, so there is nothing to register.

```bash
# 1. Install Octomind (macOS & Linux): one binary; it uses git to download the tap
curl -fsSL https://raw.githubusercontent.com/muvon/octomind/master/install.sh | bash

# 2. Sign in to the Octomind hub: it runs the models, so you manage no API keys; you pay with credits you buy in advance
octomind login

# 3. Run an agent
octomind run doctor
```

To use your own provider key instead of the hub, run `octomind configure`.

Octomind clones the tap the first time you use it. After that it looks for updates in the background, about every 15 minutes while you use it. New agents and skills are there on your next run. A new version of an agent you already use can take about a day, because Octomind caches agent files for 24 hours (`cache_ttl_hours` under `[registry]` in your config).

```bash
# Run a ready-made workflow; it reads the task from stdin
echo "Add a --json flag to the export command" | octomind workflow plan-and-build

# Create your own private or team tap, with a starter agent you can run right away
octomind tap init acme/team && octomind run team
```

---

## Agents, Skills, and Delegation

The tap has one agent per field of work: `developer`, `doctor`, `writer`, `lawyer`, `producer`, and so on. An agent does its field's work itself. Each specialty inside a field (QA test planning, contract review for one jurisdiction, lifecycle email) is a skill that loads when your request matches it. `assistant` is the global assistant and `plain` is a baseline with a one-line system prompt and no persona, used for prompt testing. A variant of an agent, with its own prompt, tools, model or safety rules, is an exception that a private tap can add; [ARCHITECTURE.md](ARCHITECTURE.md#namespaces-base-agents-variants-and-skills) says when a skill or a variant fits.

| Command | Runs |
|---------|------|
| `octomind run` | the global assistant, `assistant` |
| `octomind run developer` | the `developer` agent |
| `octomind run developer --readonly` | the `developer` agent in a session that offers only read-only tools (no shell, no delegation) |

Agents for work that splits into parts can start copies of themselves: a read-only copy to scout before a large change or to review finished work independently, or several writable copies for independent parts of a task. The global assistant also hands tasks to the agent that fits them; it declares that with the header comment `# Uses: *` in `agents/assistant/default.toml`. The rules and the lint codes are in [ARCHITECTURE.md](ARCHITECTURE.md#agents-skills-and-delegation).

---

## What's in the Registry

| Directory | What it holds | Count |
|-----------|---------------|-------|
| `agents/<ns>/default.toml` | Base agent manifests — a system prompt and capability declarations | 36 |
| `capabilities/<name>/` | Capabilities — named sets of tools an agent can ask for, each backed by a provider you can switch | 70+ |
| `agents/<ns>/skills/<skill>/SKILL.md` | Skills — instructions for one specialty (AgentSkills spec), each owned by one agent | 392 |
| `workflows/<name>.toml` | Multi-step pipelines chaining agent runs (sequential / parallel / loop / conditional) | 33 |
| `deps/<org>/<tool>.sh` | Dependency install scripts — auto-run before sessions, macOS + Linux | 160+ |
| `model/` | Fine-tuned embedding model that matches a request to capabilities, skills and agents | — |
| `bin/load` | Prints the final manifest of an agent, with its capabilities merged in; for debugging and lint | — |

The 36 agents:

| Agent | Title | What it does |
|-------|-------|--------------|
| `academic` | AI Research Assistant – Literature Reviews & Papers | An AI research assistant for literature reviews, research questions, thesis statements, paper drafts, abstracts, reviewer replies and citation checks. |
| `ai-engineer` | AI Engineer – LLM Apps, Evals, AI Governance | Builds LLM and RAG apps, runs LLM evaluation, designs prompt-injection defenses, classifies AI systems under the EU AI Act. Delivers specs, reports, memos. |
| `analyst` | AI Data Analyst – SQL, Pipelines & Spreadsheets | Answers data questions end to end: data analysis and statistics, SQL queries, warehouse pipelines, forecasting models, and Excel or Google Sheets formulas. |
| `assistant` | AI Personal Assistant – Everyday Tasks & Delegation | Does everyday work itself: inbox, meetings, writing, research, life admin, notes, task briefs. Hands specialist work to the agent that fits. |
| `chef` | AI Recipe Generator – Meal Plans & Grocery Lists | Suggests recipes from your ingredients, plans weekly meals with budget-capped priced grocery lists, scales recipes, and coaches technique with food safety. |
| `coach` | AI Coach – Goals, Career, Habits & Accountability | An AI life coach for goals and accountability, career and job search, resumes, interviews, negotiation, speaking, habits, fitness and wellbeing. |
| `community-manager` | Community Manager – Discord Moderation & Server Setup | Plans and runs online communities: Discord server setup, moderation rules and AutoMod packs, onboarding, engagement rituals and health audits. |
| `designer` | AI Design Assistant – UX Audits, Accessibility, Logos | Designs landing pages, motion specs and native Apple app flows; reviews UX and accessibility, synthesizes research and creates logos and brand kits. |
| `developer` | AI Coding Assistant – Fix Bugs & Build Features | An AI coding assistant that fixes bugs, builds features and refactors, writes tests, specs, docs and changelogs, and reviews diffs in plain language. |
| `devops` | AI DevOps Engineer – Servers, Kubernetes, CI/CD | Fixes servers and infrastructure from logs and metrics: Linux, Docker, Kubernetes, Terraform, cloud IAM and cost, CI/CD, monitoring and incident response. |
| `doctor` | AI Symptom Checker – Health Info, Labs, Urgency | Explains symptoms by urgency, lab results, medications, nutrition, sleep and medical bills with cited evidence. Information, not diagnosis or advice. |
| `family-advisor` | AI Parenting Guide – Eldercare, Benefits, Bereavement | Family help: parenting from newborn to teen, aging-parent care, benefits paperwork and the weeks after a death. Checklists and next steps, not advice. |
| `financial-planner` | AI Financial Planner – Budget, Debt, Tax, Retirement | Handles budgets and debt payoff, bookkeeping, student loans, personal tax, retirement, insurance claims, statement analysis. Education, not advice. |
| `founder` | AI Pitch Deck Generator – Idea to First Customers | Takes a product from idea to first customers: idea validation, go-to-market plan, brand, pitch deck, pricing, ads and investor outreach drafts. |
| `handyman` | AI Handyman – Home Repair & Maintenance Guide | Diagnoses home repairs with DIY-or-pro safety gates, walks through fixes, plans maintenance schedules and helps you hire and brief a contractor. |
| `hr` | AI HR Assistant – Hiring & People Operations | Runs hiring from scorecard to offer, plus onboarding, reviews, feedback scripts, performance plans and policies, with employment-law flags for counsel. |
| `lawyer` | AI Legal Assistant – Legal Research & Rights Info | Researches laws and statutes by country, explains rights, reviews contracts, and drafts demand letters for consumer and visa matters. Not legal advice. |
| `marketer` | AI Marketing Agent – Email, Growth, PR, Social | An AI marketing agent for founders and small teams: lifecycle emails and newsletters, growth plans, paid media setup, partner programs, PR and social. |
| `mechanic` | AI Mechanic – Car Warning Lights, Quotes, Used Cars | Triages car symptoms and warning lights, calls DIY versus mechanic, checks repair quotes, plans maintenance and builds used-car checklists. Safety first. |
| `mentor` | AI Mentor – Find What Went Wrong and What to Try Next | Business and personal mentor that finds why an effort missed the result you wanted, then proposes one grounded next step with a stop rule. |
| `merchant` | AI Ecommerce Assistant – Listings, Pricing, Orders | Handles seller-side ecommerce: product listings, pricing and margins, orders, refunds, marketplace accounts and store policies. Asks before any change. |
| `modeler` | AI 3D Modeling Agent – CAD, Blender, 3D Printing | AI 3D modeling agent: text to CAD parts, Blender scenes, image to 3D model, STL repair, printable designs. Delivers STEP, STL, 3MF or GLB with checks. |
| `octomind` | Octomind Assistant – Config, Taps & Workflows | Answers Octomind CLI, config, runtime and Besydr questions, edits config.toml, builds tap agents, skills, capabilities, deps and workflow pipelines. |
| `operator` | AI Web Scraper & UI Automation – Browser, Desktop, Mobile | Drives web pages, desktop and mobile apps for browser automation: scrapes data, fills forms, runs flows, posts approved copy, returns files and step logs. |
| `plain` | Plain Assistant – System Prompt Baseline | Simple AI assistant with a one-line system prompt and no persona. Use it to chat with AI, run prompt testing, and compare models against a baseline. |
| `pm` | AI Product Manager – PRDs, Roadmaps, Status Reports | Turns ideas into PRDs, stories, RICE roadmaps and OKRs, and runs delivery as an AI project manager: milestone plans, RAID logs and RAG status reports. |
| `producer` | AI Video Maker – Scripts, Ads, Edits, Uploads | AI video maker: scripts, UGC and short-form ads, explainers, motion graphics, product demos, edits, podcast clips, thumbnails, TikTok and YouTube uploads. |
| `sales-rep` | AI Sales Assistant – B2B Outreach, Proposals & CRM | B2B sales work: cold outreach copy, lead enrichment and scoring, discovery and qualification, closing and negotiation, RFP proposals, CRM and pipeline. |
| `security-analyst` | AI Cybersecurity Analyst – AppSec, SOC, Compliance | Defensive cybersecurity: code and LLM-app prompt-injection review, alert and phishing triage, incident response, GDPR and SOC 2 readiness, scam recovery. |
| `seo` | AI SEO Tool – Site Audits, Keywords, AI Visibility | Audits sites for technical, on-page and link problems, plans keyword research, content clusters and link building, and diagnoses visibility in AI answers. |
| `shopper` | AI Shopping Assistant – Product Research & Price Comparison | Compares products and prices across retailers, analyzes reviews, and suggests gifts for a person you describe. Honest trade-offs; no affiliate bias. |
| `support-agent` | AI Customer Service Agent – Ticket Triage & Success | Triages support queues, drafts replies for approval, files tickets, writes help articles and macros, scores account health, runs churn saves and renewals. |
| `travel-agent` | AI Travel Planner – Day-by-Day Itineraries & Road Trips | Builds day-by-day itineraries, road trips, budgets, transport logistics and packing lists, verifying prices and hours online. You book; it plans. |
| `tutor` | AI Tutor – Any Subject, Coding, Math, Languages | Tutors any subject, coding, math, languages and test prep with retrieval practice and Socratic hints, and drafts teacher lesson plans. Never ghostwrites. |
| `vet` | Dog Symptom Checker – AI Pet Health & Training Guide | Triages dog and cat symptoms with urgency tiers, toxin checks and home care, and coaches force-free training. Information, not a veterinary diagnosis. |
| `writer` | AI Writing Tool – Articles, Blogs, Social Posts, Slides | Writes and edits articles, blog posts, social posts, replies, fiction notes, translations and slide decks; audits drafts and publishes approved content. |

---

## Agent Names

An agent tag is `<ns>` or `<ns>:<variant>`. A namespace is the directory `agents/<ns>/`; its base agent `agents/<ns>/default.toml` is started with `octomind run <ns>`, and `<ns>:default` names the same agent. A variant `agents/<ns>/<variant>.toml` is started with `octomind run <ns>:<variant>`. Names are lowercase letters, digits and hyphens. This tap keeps one agent per field of work, so it has 36 base agents and no variants; variants are for private taps.

```
developer    → agents/developer/default.toml
devops       → agents/devops/default.toml
analyst      → agents/analyst/default.toml
```

A role in your own Octomind config with the same name as a tap agent takes priority over the tap agent.

---

## Capability System

A capability is a named set of tools, such as `websearch` or `shell`. An agent lists the capabilities it needs and says nothing about where they come from, so you can switch the provider without touching the agent. A manifest never contains `[deps]`, `[roles.mcp]`, or `[[mcp.servers]]` blocks.

```toml
# agents/<name>/default.toml

capabilities = ["core", "filesystem-read", "filesystem-write", "shell",
                "codesearch-semantic", "codesearch-structural", "versioning"]

[[roles]]
system = "..."
welcome = "..."
```

### How resolution works

1. When you start an agent, Octomind reads `capabilities/<name>/default.toml` for each capability it lists.
2. `default.toml` is a symlink to the default provider (e.g. `octofs.toml`, `duckduckgo.toml`). A provider you set in your own config replaces it.
3. Octomind merges every provider's `[deps]`, `[roles.mcp]`, and `[[mcp.servers]]` into the final manifest. `bin/load <name>` does the same merge with the default providers and prints the result.

### Capability highlights

| Capability | What it provides | Default provider |
|------------|-----------------|-----------------|
| `core` | `recall` brings back text that context compression folded away; `skill` lists, loads and removes skills by hand. A plugin sets the plan. Every agent declares it | built-in |
| `orchestration` | `tap` (hand work to an agent, create a session variant, save it once you approve) · `schedule` (run something later or repeatedly) · `monitor` (watch events) | built-in |
| `runtime` | `mcp` · `skill` · `capability` — add or remove MCP servers, skills and capabilities in the running session (high-trust; only `octomind` declares it) | built-in |
| `filesystem-read` / `filesystem-write` | read files, list directories, search file contents / create, edit and delete files, copy line ranges | `octofs.toml` |
| `shell` | run shell commands | `octofs.toml` |
| `codesearch-semantic` | `semantic_search` — find code by describing what it does | `octocode.toml` |
| `codesearch-structural` / `-graph` | file outlines, AST pattern search, symbol definitions and references / a symbol's callers, callees, imports and type hierarchies; `octocode.toml` as alternative | `octofs.toml` |
| `memory-read` / `memory-write` | persistent memory tools | `besydr.toml` |
| `board` | shared boards of tasks, notes and questions that agents of one project read and update | `besydr.toml` |
| `websearch` | web search | `duckduckgo.toml` |
| `versioning` | git commands through the shell (default); MCP servers for git, GitHub and GitLab as `git.toml`, `github.toml` and `gitlab.toml` | `octofs.toml` |

The registry also has 50+ capabilities for single fields — `legal-*`, `video-gen`, `image-gen`, `messaging-*`, `trading-crypto`, and more. [ARCHITECTURE.md](ARCHITECTURE.md#available-capabilities) describes the main ones; the `capabilities/` directory has them all.

> **Access tiers (least privilege).** Every agent declares `core` plus the tools its field needs. An agent declares `orchestration` only if it starts copies of itself or hands tasks to other agents (`grep -H '^# Uses:' agents/*/default.toml` lists the second kind). Agents that answer a question in one session do not declare it. Only `octomind` declares `runtime`. An agent does not see tools it did not declare, unless a skill it loads brings them, or your request matches the triggers of a capability and Octomind switches it on. See [ARCHITECTURE.md](ARCHITECTURE.md#capability-access-tiers-least-privilege).

### Switching providers

To switch a provider for yourself, name it in your Octomind config:

```toml
[capabilities]
websearch = "brave"
```

To change the default for everyone, edit the symlink in a checkout of this repo:
```bash
# Switch websearch from DuckDuckGo to Brave
ln -sf brave.toml capabilities/websearch/default.toml

# Or reset all defaults
bash scripts/setup-symlinks.sh
```

### Debugging resolution

```bash
# Inspect the fully merged manifest for an agent
bin/load developer

# Validate capability resolution for every agent in the registry
bash scripts/validate-capabilities.sh
```

---

## Workflows

A workflow runs several agents in order, in parallel, in a loop or on a condition, and passes the output of each step to later steps by name. It is a TOML file of its own, separate from the agents, and each agent step or sub-step is one `octomind run`. A workflow reads its input from stdin and stops with an error if there is none:

```bash
octomind workflow develop < spec.md      # implements an existing spec, checked by a second agent
echo "Review the current changes" | octomind workflow deep-review   # code review from five angles
octomind workflow decode < letter.txt    # confusing bill/lease/letter → verified plain-language decode
octomind workflow launch < idea.md       # product idea → go/no-go → go-to-market kit
```

33 ready-made workflows ship in `workflows/`: build, content, research, and everyday-life ones. [workflows/README.md](workflows/README.md) lists them all. A step names an agent and, where it needs a specialty, the skills to load first: `role = "developer"`, `skills = ["spec-authoring"]`. To write your own, ask the `octomind` agent; its `octomind-workflow` skill covers the format.

---

## Skills

A skill is a `SKILL.md` file with the instructions for one specialty of an agent ([AgentSkills](https://agentskills.io) spec). It loads by itself when your message matches its rules.

```markdown
---
name: commit-conventions
title: "Commit Conventions"
description: "Apply commit message and branch naming conventions when creating a branch, preparing a commit, or reviewing changes for a pull request."
license: Apache-2.0
compatibility: "Requires git. Works with any git-based project."
capabilities: versioning
rules:
  - file(.git) content(commit)
---
```

- `rules:` says when the skill loads by itself, with checks such as `content()`, `match()`, `semantic()`, `file()`, `grep()` and `env()`. A skill without `rules:` loads only when you, the agent or a workflow step names it.
- `capabilities:` lists the capabilities to switch on when the skill loads.
- A skill at `agents/<ns>/skills/<name>/SKILL.md` belongs to that agent and its variants because of where it lives, so leave `domains:` out of the frontmatter. For work from another field, delegate to that field's agent or run it directly.
- An optional `validate` script next to `SKILL.md` checks the agent's answer. It is off by default; set `auto_validation = true` under `[skills]` in your Octomind config to run it.

To load skills from the start, name them when you run the agent that owns them:

```bash
OCTOMIND_SKILLS=programming-rust,spec-authoring octomind run developer
```

`semantic()` rules and capability auto-activation compare your message with short phrases, using the embedding model from `model/`. [model/README.md](model/README.md) covers how it is trained.

---

## Dependency Scripts

A capability can need a program on your machine. Before the session starts, Octomind runs that program's `deps/<org>/<tool>.sh`, which installs it if it is missing. If the script fails, the session does not start and you see the script's error.

```toml
# inside a capability file
[deps]
require = ["astral-sh/uv", "nodejs/node"]
```

Every dep script must:

1. **Source `deps/lib/platform.sh`** — all platform helpers come from there, never re-implemented
2. **Be idempotent** — exit 0 immediately if the tool is already installed
3. **Cover macOS + Linux** — brew on macOS; on Linux the system package manager (apt/dnf/pacman/zypper/apk) for root and a per-user install for everyone else, never `sudo`
4. **Carry the required header** (parsed by tooling) and a companion `.md` doc:

```bash
# dep: astral-sh/uv
# type: dep
# description: uv - Python package and project manager with uv and uvx; installer needed to launch the uvx-based MCP servers in this tap
# check: uv
# https://github.com/astral-sh/uv
```

`type: mcp` marks scripts that exist to make an MCP server runnable; `type: dep` marks standalone CLI tools. The registry ships 160+ scripts — run `bash scripts/lint-deps.sh` to validate them.

---

## Repository Layout

```
agents/<ns>/default.toml         # Base agent — one directory per field of work
agents/<ns>/skills/<skill>/SKILL.md  # Owned skills: used by that namespace only
capabilities/<name>/            # Capability definitions
  default.toml                  # Symlink → active provider (e.g. octofs.toml)
  <provider>.toml               # [deps], [roles.mcp], [[mcp.servers]]
deps/<org>/<tool>.sh            # Dependency install scripts (+ companion .md)
deps/lib/platform.sh            # Shared platform detection helpers
workflows/<name>.toml           # Multi-step pipelines — octomind workflow <name>
model/                          # Embedding model for capabilities, skills and agent routing
bin/load                        # Prints an agent's final manifest, capabilities merged (stdout)
scripts/                        # Lint + validation tooling
templates/                      # Canonical templates for agents, skills, deps, capabilities
scaffolds/tap/                  # Source of truth for `octomind tap init` (new user taps)
ARCHITECTURE.md                 # Design doc — read before making changes
CONTRIBUTING.md                 # Contribution guidelines
```

### Taps

This repo is the **default tap**. It is always active and lives in `~/.local/share/octomind/taps/`. Octomind refreshes that clone in the background, about every 15 minutes while you use it, and each refresh discards local edits. You can add your own taps on top:

```bash
octomind tap myorg/agents                  # add a GitHub tap (checked before the default)
octomind tap myorg/agents /path/to/repo    # add a local tap (no clone)
octomind tap                               # list active taps
octomind untap myorg/agents                # remove a tap
```

### Create your own tap

One command creates a private or public tap from the scaffold in
[`scaffolds/tap/`](scaffolds/tap/):

```bash
octomind tap init acme/team
```

This renders the scaffold into `./octomind-team/`, validates it, initializes
Git, and registers it as a local tap, so you can run the starter agent right away:

```bash
octomind run team
```

Options:

```bash
octomind tap init acme/team --dir ../team-tap      # destination (default ./octomind-<name>; must be empty)
octomind tap init acme/team --agent ops            # starter agent's name (default: the tap name); the agent is agents/<name>/default.toml
```

The tap id `owner/name` maps to the GitHub repository `owner/octomind-<name>`.
Pick a name whose repository does not exist yet and that does not shadow an
active tap (`octomind tap` lists them; `muvon/tap` is the built-in default).

`init` creates no remote and pushes nothing. To publish, create the repository
and push from the generated directory:

```bash
gh repo create acme/octomind-team --private --source . --remote origin
git add -A && git commit -m "chore: scaffold tap"
git push -u origin HEAD
```

On other machines, add it with `octomind tap acme/team`. That command clones
`github.com/acme/octomind-team`, so a private repository needs Git access
(SSH key or `gh auth login`).

The scaffold is read from the installed default tap, not from a local checkout
of this repository. `scaffolds/tap/` here is the single source of truth for the
generated layout; any GitHub template repository is only a synchronized mirror.

### Placeholder variables

Octomind fills in placeholders when it loads a manifest. `octomind vars` lists the runtime ones:

| Placeholder | Behaviour |
|-------------|-----------|
| `{{INPUT:KEY}}` | Prompts once, stores in `~/.local/share/octomind/inputs.toml` — for global secrets (API tokens) |
| `{{ENV:KEY}}` | Reads the environment; if unset, prompts and saves to `./.env` — for project-scoped values |
| `{{CWD}}`, `{{DATE}}`, … | Runtime context — use in `welcome` only, never in `system` (breaks prompt caching) |

---

## Contributing

**The most valuable contribution is expertise, not code.** If you have domain knowledge — medicine, law, finance, security, DevOps — you can ship a skill that makes an agent better at your field, or an agent for a field the tap does not cover yet.

```bash
# 1. Start from the canonical template
mkdir agents/<name>
cp templates/agent.toml agents/<name>/default.toml

# 2. Edit: capabilities and the system prompt (XML-tagged blocks)

# 3. Validate
bash scripts/lint-manifests.sh agents/<name>/default.toml
bash scripts/validate-capabilities.sh
bin/load <name>
```

Key rules:

- Agents declare `capabilities = [...]` only — never `[deps]`, `[roles.mcp]`, or `[[mcp.servers]]` in a manifest
- System prompts use XML-tagged blocks in canonical order (`<identity>` → … → `<critical>`), 200–1000 words
- Exactly one `[[roles]]` entry; never set `name` (injected at runtime from the tag)
- New capabilities need a `config.toml` with triggers, a provider file, and both a `link` line and a `DECLARED` entry in `setup-symlinks.sh`

Full guidelines: [CONTRIBUTING.md](CONTRIBUTING.md) · Design doc: [ARCHITECTURE.md](ARCHITECTURE.md) · Agent conventions: [AGENTS.md](AGENTS.md)

---

## License

Apache 2.0 — see [LICENSE](LICENSE).

**Octomind** by [Muvon](https://muvon.io) | [Website](https://octomind.run) | [Documentation](https://octomind.run/docs/)

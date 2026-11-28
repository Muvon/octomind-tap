---
name: octomind-runtime
title: "Octomind Runtime & Tool Surface"
description: "How octomind assembles a session: tap tag resolution, capability auto-activation, skills, gating, sandbox. Use when a tool or skill did or did not appear."
license: Apache-2.0
compatibility: "Requires: octomind binary. macOS/Linux/Windows."
rules:
  - match((?i)\bauto.?activat)
  - match((?i)\b(LRU|eviction|domain gating|tool surface)\b)
  - match((?i)\b(tap|capability|skill) (resolution|resolve|priority)\b)
  - match((?i)\.agents/(tools|skills|plugins)\b)
  - semantic(why is this tool or skill not available in my session)
metadata:
  version: "1.1"
  tags: "octomind runtime capabilities skills taps"
---

## Overview

This skill explains how a session's tool surface comes to exist: how a tag resolves through taps into a manifest, which tools are built in, how capabilities turn into running MCP servers, how the auto-activator decides without an LLM in the loop, and how skills, plugins, local tools, and the sandbox fit in.

It covers resolution, not authoring — writing manifests, capabilities, deps, and skills belongs to the `tap-*` authoring skills.

## Mental model

Every exposed tool costs prompt tokens on every turn, and a wide tool zoo makes the model pick wrong tools. So the surface starts small and grows on demand: capabilities load when intent matches, and the least-recently-used one is evicted when the active set is full.

Two layers stack. Static comes from the role's manifest at boot; dynamic is what a capability adds at runtime. Eviction may tear down only the dynamic layer — a server the role statically owns is never killed.

## Rules

### Tap resolution

A tap is a Git repo or local directory holding `agents/<name>/default.toml`, `agents/<name>/skills/<skill>/`, `capabilities/<name>/`, `skills/<skill>/`, `deps/<org>/<tool>.sh`, `workflows/<name>.toml`, and optionally `plugins/`. `octomind tap user/repo` clones `github.com/user/octomind-repo` into `<data_dir>/taps/user/octomind-repo`; `octomind tap user/repo <path>` links a local directory instead. The built-in tap (`[registry].tap`, default `muvon/tap`, at `[registry].ref`) is always loaded last, after the taps the user added.

Priority: user taps in the order added, then the built-in tap. The first tap providing a tag, skill, capability, or workflow wins. A capability can be pinned explicitly: `octomind/<name>` for the baseline tap, `<org>/<name>` for a connected tap.

Running a tap agent tag: fetch the manifest (cached per `[registry].cache_ttl_hours`), expand `capabilities = [...]`, resolve `{{INPUT:KEY}}` (persistent store `inputs.toml`, prompted once) and `{{ENV:KEY}}` (environment, else prompted and saved to `./.env`), run `[deps] require` scripts before MCP init, inject the tag as the role name, merge into config, start the session. In non-interactive child runs a missing value is an error, not a prompt.

### Agent tags

Each agent namespace is a directory `agents/<ns>/`. Its base agent is `agents/<ns>/default.toml` with the tag `<ns>`; a variant is `agents/<ns>/<variant>.toml` with the tag `<ns>:<variant>`, and `<ns>:default` names the same agent as `<ns>`. Skills under `agents/<ns>/skills/` belong to the namespace, so the base agent and every variant get them. A base agent that declares `orchestration` reaches its own variants without a `# Uses:` header; only a base agent carries `# Uses:`, with entries `<ns>`, `<ns>:<variant>` or `*`. The muvon tap keeps one agent per field of work and has no variants. A TAG is looked up as a local `[[roles]]` entry first, so a local role always wins over a tap agent of the same name. If no role matches, the name is read as a tap agent: `octomind run developer` starts the `developer` agent. Plain `octomind run` starts `assistant`, the global assistant. The same rules apply to `octomind acp`, `octomind server`, and `/role`. Without a `role`, `tap` matches the prompt to an agent the caller may reach.

`{{SPECIALISTS}}` and `{{USES}}` in a tap manifest's `system` are not expanded, so one left in a manifest reaches the model as written. The tap registry lint rejects them. An agent that declares `orchestration` sends a task with `tap(action="run", prompt=…)`; the child is a copy of the same agent in a fresh session when `role` is the caller's own name or when the caller has no `# Uses:` header and sends no `role`; a copy cannot start further copies. `readonly: true` starts a read-only copy: only tools whose MCP `readOnlyHint` is true are offered and executed, a tool with no hint counts as mutable, shell runners are not offered, and a read-only session cannot delegate. The global assistant declares `# Uses: *` and reaches every other agent. A caller that is not a tap agent reaches every installed agent. `{{CWD}}` and `{{DATE}}` change every session, so tap manifests put them in `welcome` only.

### Built-in tools

| Server | Tools | Granted by |
|--------|-------|------------|
| `core` | `recall` (only when compression attention is enabled) | `core` capability |
| `orchestration` | `tap`, `schedule`, `monitor` | `orchestration` capability |
| `runtime` | `mcp`, `skill`, `capability` | `runtime` capability |
| `local` | scripts in `.agents/tools/` | always, per workdir |

In this tap only `octomind` declares `runtime`.

There is no plan tool: a plugin sets the plan, and `/plan` only displays it.

Session variants use `orchestration:tap`. Create a session variant with `tap(action="create", name=slug, description=description, system=system, tools=tools)`. Use a variant slug for `name`, list exact tool names (no wildcards) in `tools`, and pass `model` only to override the model. Run it with `tap(action="run", role=returned_tag, prompt=task)`. Only after the user explicitly approves saving that variant, call `tap(action="persist", role=returned_tag)`.

Other `tap` actions: `run` (background child; `prompt`, optional `workdir`, optional `role` (the caller's own name starts a copy of itself); without a `role` the runtime compares the prompt with the `# Title:` and `# Description:` of the agents the caller may reach, which are the agents its `# Uses:` header declares, or every installed agent when the caller is not a tap agent, and starts the closest one if it is clearly ahead. A tap agent with no `# Uses:` header and no `role` starts a copy of itself. With the Besydr plugin connected, Besydr's decision model confirms or overrules the pick; when it gives no answer, the pick stands. With no match it starts nothing and reports that no agent matches the task. The result is `{id, role, title, workdir, message}`; pass `session=<id>` to continue a run, otherwise the child starts with zero context), `list`, `stop`, `send`, `capability` (push an intent through the auto-activation path), and `workflow` (list, show, or run a tap workflow in the background). Run ids look like `tap-developer-a3f1c2`; results arrive in a later turn.

### Capability anatomy

`config.toml` carries a required non-empty `triggers = [...]` and optional `domains = [...]`; missing either file or triggers means the capability fails to resolve. `<provider>.toml` carries `[deps]`, `[roles.mcp]`, and `[[mcp.servers]]`; the provider comes from the `[capabilities]` config map, else `default`. Its `# Title:` and `# Description:` header feed `list` and `discover`.

The `capability` tool (on `runtime`): `list`, `discover` (semantic match over triggers, keyword fallback), `enable`, `disable`. Activation registers each server with a filter computed from `allowed_tools`; a server already in the role's static config is not re-registered, the capability extends its filter instead. A capability with no servers but non-empty `[deps]` is a toolchain capability — running the installers is the activation.

### Auto-activation

Runs before every API request when `auto_capabilities = true`, on fresh user messages only. Steps: skip system-managed text; strip XML blocks so pasted content cannot drive matches; bail if fewer than 8 non-whitespace characters remain; drop already-active, out-of-domain, and env-unready capabilities (any `{{ENV:KEY}}` in a server's `env` or `headers` that is unset); embed the intent once; score each capability as the mean of its top-3 trigger cosines.

| Constant | Value | Purpose |
|----------|-------|---------|
| `AUTO_ACTIVATE_THRESHOLD` | `0.68` | Minimum mean-of-top-3 cosine |
| `AUTO_ACTIVATE_MARGIN` | `0.05` | Required gap between top-1 and top-2 |
| `AUTO_ACTIVATE_TOP_K` | `3` | Triggers averaged per capability |

The embedding model is `muvon/octomind-embed` (int8 ONNX). The margin gate is why two near-tied capabilities cause abstention rather than a coin flip. With the Besydr plugin connected, Besydr's decision model can veto a weak cosine winner or promote a pick when cosine abstained. Silent no-ops: toggle off, not a fresh user message, intent too short, embedding model still downloading, nothing eligible, or no score clearing the gate.

### Domain gating

The session domain is the name of the active agent. An empty `domains` list means universal; a non-empty one restricts the capability. The gate applies everywhere — `list`, `discover`, auto-activation, `enable`, and `OCTOMIND_CAPABILITIES` — with no bypass. With no domain set, only universal capabilities survive.

### LRU eviction

At most four runtime-activated capabilities per session. Activating a fifth disables the least-recently-used first. Recency means successful tool use, not activation order. Eviction is the only auto-disable — no time decay. Capabilities preloaded from the manifest are static and never counted.

Shared servers are safe: each capability records which tools it registered per server, and the process is killed only when the role does not own the server statically and no other active capability references it.

### Skills

Discovery order, first name wins: tap `skills/` directories and each agent's `skills/` directory, `<workdir>/.agents/skills/`, `~/.config/agents/skills/`, Agent Plugin skill directories, then generated skills from learning evolution.

Three activation methods: `OCTOMIND_SKILLS` preloads at session start; declarative `rules:` auto-activate on fresh user messages when `[skills] auto_activation` is on and the skill is bound to the session domain: owned by that agent by location, or listing it in `domains:` (or `*`); manual `/skill <name>` or `skill(action="use")`. With the Besydr plugin connected, Besydr's decision model may pick a skill from the domain pool when every rule abstained.

The parser reads `name`, `description`, `compatibility`, `license`, `allowed-tools`, `capabilities`, `domains`, and `rules`; other keys are ignored, and a skill missing `name` or `description` is skipped. Files under `scripts/`, `references/`, and `assets/` are listed with absolute paths in a Skill Resources section on activation. Declared `capabilities` are enabled with the skill.

### Agent Plugins

Directories with a `plugin.json` (Agent Plugins 1.0.0 schema) are scanned from tap `plugins/`, `<workdir>/.agents/plugins/`, and `~/.config/agents/plugins/`. Their `skills/<name>/SKILL.md` join skill discovery and their `mcp.json` declares MCP servers. A bad manifest rejects the plugin; a bad skill or server skips only that part.

### Local tools

An executable script at `<workdir>/.agents/tools/<name>` becomes a tool on the `local` server — rediscovered every turn, role-agnostic, no config. The filename is the tool name (`[A-Za-z0-9_-]+`). The leading comment block (`#`, `//`, or `--`, first 80 lines) declares `@description` and repeatable `@param NAME TYPE DESC`; prefix the name with `*` for required. Params arrive as JSON on stdin and as `OCTOMIND_PARAM_<NAME>` env vars; stdout is the result, non-zero exit is an error, default timeout 300 s.

### Sandbox

`sandbox = true` or `--sandbox` restricts filesystem writes to the launch directory at OS level — Landlock on Linux 5.13+, Seatbelt on macOS — including child processes, shell, and MCP servers.

## Examples

### Example 1: "the tool never showed up"

Work the chain in order: is the capability in the role's `capabilities` list or expected to auto-activate; does its `config.toml` have triggers; is the session domain in its `domains`; are its `{{ENV:}}` keys set; did the intent clear 0.68 with a 0.05 margin; was it evicted by the four-capability cap. Each step has a distinct fix.

### Example 2: auto-activation ignores a short message

❌ Bad: expecting `do it` to activate a capability.

✅ Good: state the intent — `query the postgres schema`.

What changed: messages under 8 non-whitespace characters are skipped deliberately; short acknowledgments embed noisily.

### Example 3: two database capabilities, neither activates

That is the margin gate abstaining on a near tie. Name the engine, or call `capability(action="discover", intent=...)` and enable explicitly.

## Checklist

- [ ] Symptom traced to a stage: tap resolution, placeholders, capability activation, domain or env gate, or eviction?
- [ ] Capability has `config.toml` with non-empty `triggers`?
- [ ] Session domain matches the capability's `domains`, or the list is empty?
- [ ] Skill auto-activation has `rules:` and is bound to the agent, by location or a matching `domains:` entry?
- [ ] Local tool executable, extensionless, and carrying an `@description` header?
- [ ] Eviction explanation checks static ownership and refcount before claiming a server was killed?

## Composition / References

- Pairs with `octomind-config` for `[capabilities]`, `[taps]`, `[skills]`, and `[registry]`.
- Pairs with `octomind-cli` for `octomind tap`, `/skill`, `/mcp`, and `OCTOMIND_*` variables.
- Octomind docs: `doc/usage/16-token-efficiency.md`, `doc/usage/15-skills.md`, `doc/usage/17-local-tools.md`, `doc/integration/04-tap-system.md`, `doc/usage/07-mcp-tools.md`

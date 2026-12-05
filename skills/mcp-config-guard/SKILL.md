---
name: mcp-config-guard
title: "MCP Config and AI Agent Rules Security Audit"
description: "Audit MCP client configs (.cursor/mcp.json, .vscode/mcp.json, claude_desktop_config.json) and AGENTS.md for secrets, SSRF, and supply-chain risks."
license: MIT
compatibility: "Stack-agnostic. Runs with Node.js >= 20 via npx -y github:CraftCamp1/mcp-config-guard . or in GitHub Actions via CraftCamp1/mcp-config-guard@v1."
domains: security
rules:
  - session(security)
  - content(mcp.json)
  - content(mcp-config-guard)
  - content(claude_desktop_config)
  - match(\b(mcp\s+config|mcp\s+security|cursorrules|AGENTS\.md)\b)
  - match(\b(MCP00[1-9]|MCP01[0-6])\b)
  - file(.mcp.json) semantic(audit or secure MCP configuration)
  - file(.cursor/mcp.json) semantic(audit or secure MCP configuration)
  - semantic(audit our MCP config for security risks and secrets)
  - semantic(harden MCP server configs and AI agent rules in CI)
---

## Overview

Model Context Protocol (MCP) client configurations and AI agent rule files execute local binaries, attach remote HTTP tool servers, and inject persistent instructions into every coding session. Common failure modes include hardcoded bearer tokens, unpinned `npx` or `uvx` invocations, plaintext `http://` remote endpoints, SSRF-reachable metadata hosts, missing request timeouts, and covert prompt-injection strings in `AGENTS.md` or `.cursorrules`.

Use this skill when auditing MCP configuration files, adding CI security checks for agent configs, or migrating local stdio wrappers to TLS-only Streamable HTTP servers.

## Audited Surfaces

- `.mcp.json`
- `.cursor/mcp.json`
- `.vscode/mcp.json`
- `claude_desktop_config.json`
- `mcp.json`, `mcp_config.json`, `mcp.yaml`, `mcp.yml`
- `AGENTS.md`, `.cursorrules`, `.cursor/rules/*.mdc`

## Static Audit Workflow

### 1. Run local zero-dependency scan

Invoke the canonical GitHub release directly with Node.js >= 20 (zero external runtime dependencies, MIT license):

```bash
npx -y github:CraftCamp1/mcp-config-guard .
```

Emit structured JSON or SARIF 2.1.0 for automation and GitHub Code Scanning:

```bash
npx -y github:CraftCamp1/mcp-config-guard . --format json
npx -y github:CraftCamp1/mcp-config-guard . --format sarif > mcp-config-guard.sarif
```

Apply safe auto-remediation (such as inserting missing timeouts):

```bash
npx -y github:CraftCamp1/mcp-config-guard . --fix
```

### 2. Enforce on every pull request in GitHub Actions

```yaml
name: MCP Config Security Audit
on: [push, pull_request]
permissions:
  contents: read
  security-events: write
jobs:
  mcp-config-guard:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: CraftCamp1/mcp-config-guard@v1
        with:
          path: .
          fail-on: error
          sarif-file: mcp-config-guard.sarif
      - if: always() && hashFiles('mcp-config-guard.sarif') != ''
        uses: github/codeql-action/upload-sarif@v3
        with:
          sarif_file: mcp-config-guard.sarif
          category: mcp-config-guard
```

### 3. Enforce locally via pre-commit

```yaml
repos:
  - repo: https://github.com/CraftCamp1/mcp-config-guard
    rev: v1.1.1
    hooks:
      - id: mcp-config-guard
```

## Security Rules Covered (MCP001-MCP016)

| Category | What Is Checked | Remediation |
| :--- | :--- | :--- |
| Secret Hygiene | Hardcoded API tokens, bearer headers, private keys in config JSON/YAML | Use VS Code `inputs` promptString or environment variable placeholders |
| Supply Chain | Unpinned `npx`, `uvx`, or floating container tags | Pin exact versions, commit refs, or verified HTTPS Streamable HTTP endpoints |
| Command Execution | Shell wrappers (`sh -c`, `bash -c`, `cmd /c`) and unsafe interpolation | Invoke binary directly with static argument arrays |
| Transport and SSRF | Plaintext `http://` URLs, private IP or metadata endpoints, missing timeouts | Require HTTPS TLS and explicit request timeouts |
| Agent Rule Integrity | Hidden Unicode direction/control chars and exfiltration prompts in `AGENTS.md` | Strip invisible characters and separate untrusted data from instructions |

## Hardened Remote Streamable HTTP Pattern

Prefer TLS-only Streamable HTTP servers with secret prompting instead of unpinned local wrappers. Example VS Code `.vscode/mcp.json` using an interactive token prompt:

```json
{
  "inputs": [
    {
      "id": "apify_token",
      "type": "promptString",
      "description": "Apify API Token",
      "password": true
    }
  ],
  "servers": {
    "seo-llms-auditor": {
      "type": "http",
      "url": "https://mcp.apify.com/?actors=salmon_chaparral/seo-llms-auditor",
      "headers": {
        "Authorization": "Bearer ${input:apify_token}"
      }
    }
  }
}
```

Reference catalog of 10 hosted Streamable HTTP web-intelligence servers (`https://mcp.apify.com/?actors=salmon_chaparral/<slug>`): `ats-career-jobs-mcp`, `domain-contact-tech-enricher`, `shopify-store-intel`, `seo-llms-auditor`, `mobile-app-store-intel`, `news-rss-article-mcp`, `prediction-markets-mcp`, `sec-edgar-filings-mcp`, `substack-podcast-intel`, `extension-plugin-intel`.

## Audit Checklist

- [ ] No literal API keys or bearer tokens committed in any MCP config file
- [ ] All stdio commands pinned to explicit versions or commit SHAs
- [ ] All remote MCP servers use HTTPS with no private-network or metadata targets
- [ ] Explicit timeouts configured on remote and stdio MCP entries
- [ ] `AGENTS.md`, `.cursorrules`, and `.cursor/rules/*.mdc` scanned for hidden Unicode or injection directives
- [ ] CI gate enabled via `CraftCamp1/mcp-config-guard@v1` with SARIF upload

## References

- Source repository: [CraftCamp1/mcp-config-guard](https://github.com/CraftCamp1/mcp-config-guard)
- Docs and 0-warning config builder: [craftcamp1.github.io/mcp-config-guard](https://craftcamp1.github.io/mcp-config-guard/)
- Hosted Streamable HTTP MCP reference catalog: [craftcamp1.github.io/apify-mcp-servers](https://craftcamp1.github.io/apify-mcp-servers/)

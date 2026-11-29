# muvon/besydr

Besydr (https://besydr.com) is the plugin Octomind installs by default. Its binary also runs an MCP server with two tools, `memory` and `fetch`. Four tap capabilities use it, and it is their default provider:

| Capability | Provider file | Tool exposed | What it's for |
|------------|---------------|--------------|---------------|
| `memory-read` | `capabilities/memory-read/besydr.toml` (default) | `memory` | Search notes agents stored, lessons Besydr learned from past sessions, and the project's `.box/` Markdown docs. |
| `memory-write` | `capabilities/memory-write/besydr.toml` (default) | `memory` | Store a note and delete a stored note. |
| `knowledge` | `capabilities/knowledge/besydr.toml` (default) | `memory` | Search the project's `.box/` docs together with stored notes and lessons, and read one entry in full. |
| `webfetch` | `capabilities/webfetch/besydr.toml` (default) | `fetch` | Read one or several URLs or local files; return only the passages or lines that match. |

All four capabilities start the same `besydr mcp` process. `memory-read`, `memory-write` and `knowledge` grant the same `memory` tool. It is one tool, so this provider does not enforce the read and write split: an agent with only `memory-read` can also store and delete. Both tools are free for every client.

## MCP Server

- Package: `besydr` (binary installed by Besydr's installer)
- Transport: `stdio`
- Command: `besydr mcp`

The dep script runs `curl -fsSL https://cdn.besydr.com/install.sh | sh` on macOS and Linux. The installer verifies a signed manifest and installs to `$HOME/.local/bin`; `BESYDR_INSTALL_DIR` changes the folder. On Windows it runs `irm https://cdn.besydr.com/install.ps1 | iex` in PowerShell, which installs to `%LOCALAPPDATA%\besydr\bin` and adds that folder to the user PATH.

## Authentication

| Variable | Required | Description |
|----------|----------|-------------|
| none | No | Both tools need no key or account. |

## Available Tools

| Tool | Description |
|------|-------------|
| `memory` | One tool with an `action` parameter. `search`: `query` is a string or a list of strings; searches stored notes, lessons Besydr learned from past sessions, and the project's `.box/` docs. `show`: `id` returns the full text of one entry. `store`: `content`, with optional `title`, `tags`, `global` and `supersedes`. `delete`: `id`; only entries stored through this tool. |
| `fetch` | Reads one or several URLs or local files (`source` is a string or a list). With `query` it returns only the passages that match the meaning; with `pattern` (a regex) only the matching lines; with neither, the full text. File types: `.html`, `.txt`, `.md`, `.pdf`, `.docx`. |

## Configuration Example

```toml
[[mcp.servers]]
name = "besydr"
type = "stdio"
command = "besydr"
args = ["mcp"]
timeout_seconds = 300
tools = []
```

## Links

- [Homepage](https://besydr.com)

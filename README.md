# 🧬🤖 Isabl MCP Server

[![CI](https://github.com/juanesarango/isabl-mcp/actions/workflows/ci.yml/badge.svg)](https://github.com/juanesarango/isabl-mcp/actions/workflows/ci.yml)
[![PyPI](https://img.shields.io/pypi/v/isabl-mcp?style=flat-square)](https://pypi.org/project/isabl-mcp/)
[![MCP](https://img.shields.io/badge/MCP-compatible-blue?style=flat-square)](https://modelcontextprotocol.io)
[![Context7](https://img.shields.io/badge/Open%20in-Context7-green?style=flat-square)](https://context7.com/juanesarango/isabl-mcp)

_Talk to your genomics data. MCP server + knowledge base for the [Isabl](https://docs.isabl.io) platform._

> [!TIP]
> 👋 New to Isabl? Isabl is **free to use** for Research and Academy. 🔐 [Request Access Here](https://github.com/papaemmelab/isabl_cli/issues/new?title=Request%20Access%20to%20Isabl&body=%23%23%20User%20Information%0A-%20**GitHub%20Username%3A**%20%0A-%20**Institution%3A**%20%0A-%20**Use%20Purpose%3A**%20(Individual%20%2F%20Academic%2FResearch%20%2F%20Commercial))
> 📖 [View Documentation](https://docs.isabl.io)

## Install

### ![Claude Logo](https://cdn.simpleicons.org/claude?size=18) Claude Code 

```text
/plugin marketplace add juanesarango/isabl-mcp
/plugin install isabl
```

Installs the MCP server (11 tools) + 8 guided skills as `/isabl-*` slash commands (type `/isabl` to see all). Credentials are auto-discovered from `~/.isabl/settings.json`. For MCP only (no skills): `claude mcp add isabl -- uvx isabl-mcp`.

### ![Cursos Logo](https://cdn.simpleicons.org/cursor?size=18) Cursor

[![Install MCP Server](https://cursor.com/deeplink/mcp-install-dark.svg)](https://cursor.com/en/install-mcp?name=isabl&config=eyJjb21tYW5kIjogInV2eCIsICJhcmdzIjogWyJpc2FibC1tY3AiXSwgImVudiI6IHsiSVNBQkxfQVBJX1VSTCI6ICJodHRwczovL3lvdXItaXNhYmwtaW5zdGFuY2UuY29tL2FwaS92MS8iLCAiSVNBQkxfQVBJX1RPS0VOIjogInlvdXItdG9rZW4taGVyZSJ9fQ%3D%3D)

Click the badge above, or add to `.cursor/mcp.json`:

```json
{
  "mcpServers": {
    "isabl": {
      "command": "uvx",
      "args": ["isabl-mcp"],
      "env": {
        "ISABL_API_URL": "https://your-isabl-instance.com/api/v1/",
        "ISABL_API_TOKEN": "your-token"
      }
    }
  }
}
```

### ![Codex Logo](https://img.icons8.com/fluency/18/chatgpt.png) Codex 

Add to `~/.codex/config.toml`:

```toml
[mcp_servers.isabl]
command = "uvx"
args = ["isabl-mcp"]
env = { "ISABL_API_URL" = "https://your-isabl-instance.com/api/v1/", "ISABL_API_TOKEN" = "your-token" }
```

### ![MCP Logo](https://cdn.simpleicons.org/modelcontextprotocol?size=18) Other MCP clients

```bash
uvx isabl-mcp        # run directly, no install needed
pip install isabl-mcp # or install globally
```

Works with any MCP-compatible client (Windsurf, Zed, Claude Desktop, etc.), on both the
`mcp` 1.x and 2.x lines.

> [!NOTE]
> `isabl-mcp` **0.2.0 and earlier** cannot run against `mcp` 2.x — they import
> `mcp.server.fastmcp`, which 2.0 renamed to `mcp.server.mcpserver`, so the server exits
> with `ModuleNotFoundError: No module named 'mcp.server.fastmcp'`. Use 0.2.1+, or pin the
> older line explicitly: `uvx --with "mcp<2" isabl-mcp`.

> [!TIP]
> You can use the Isabl MCP directly through <img src="https://upstash.gallerycdn.vsassets.io/extensions/upstash/context7-mcp/1.0.1/1754329920224/Microsoft.VisualStudio.Services.Icons.Default" height="16"> **[Context7](https://context7.com/juanesarango/isabl-mcp)**


## What's included

| Component | Claude Code Plugin | MCP only (Cursor, Codex, etc.) |
|-----------|-------------------|------------------------|
| 11 MCP tools (query, debug, search) | ✅ | ✅ |
| 8 MCP prompts (guided workflows) | ✅ | ✅ (client support varies) |
| 8 skills (`/isabl-*` slash commands) | ✅ | ❌ (Claude Code only) |
| Knowledge base (347 docs) | ✅ | ✅ |
| Auto-discover credentials | ✅ | ✅ |

## Credentials

The server auto-discovers your API URL and token from `~/.isabl/settings.json` (created by `isabl_cli login`). No env vars needed if you've already logged in.

You can also set them explicitly:

```bash
export ISABL_API_URL="https://your-isabl-instance.com/api/v1/"
export ISABL_API_TOKEN="your-token"
```

Env vars always take precedence over the settings file.

## What can I ask?

> "Show me all failed analyses in project 102"

> "How many WGS experiments do we have for patient ISB_H000001?"

> "Analysis 12345 failed. Show me the error logs and help me figure out what went wrong"

> "Get the VCF file paths from all succeeded MUTECT analyses in project 102"

> "How do I write a new paired tumor-normal application?"

> "Give me a summary of project 102"

## Tools (11)

| Tool | Description |
|------|------------|
| `isabl_query` | Query any API endpoint with Django-style filters |
| `isabl_get_tree` | Get Individual → Sample → Experiment → Analysis hierarchy |
| `isabl_get_results` | Get result file paths from a completed analysis |
| `isabl_get_logs` | Read stdout/stderr/script logs from any analysis |
| `get_apps` | Search for installed applications by name |
| `get_app_template` | Generate boilerplate code for a new application |
| `merge_results` | Collect and preview result files across multiple analyses |
| `project_summary` | Get project stats: experiment counts, analysis breakdown |
| `search_knowledge` | Search 347 docs from Isabl's code, docs, and API specs |
| `get_knowledge_tree` | Browse the hierarchical knowledge tree |
| `get_knowledge_doc` | Get full content of any knowledge base document |

## Skills (8) — Claude Code only

Skills are guided multi-step workflows available as `/isabl-*` slash commands. Included automatically with the plugin install.

| Skill | Purpose |
|-------|---------|
| `/isabl-query-data` | Query data from Isabl API |
| `/isabl-write-app` | Create a new Isabl application |
| `/isabl-monitor-analyses` | Track analysis status |
| `/isabl-debug-analysis` | Debug a failed analysis |
| `/isabl-merge-results` | Aggregate results across analyses |
| `/isabl-submit-data` | Submit new sequencing data |
| `/isabl-project-report` | Generate project status reports |
| `/isabl-run-pipeline` | Run multiple apps as pipeline |

## How it works

```
You (plain English) → AI Assistant → MCP Server → Isabl API → Your data
                                  |
                                  └→ Knowledge Base → Platform docs & code
```

The AI assistant uses the MCP tools to query your Isabl instance in real time, and the built-in knowledge base to understand Isabl concepts, API patterns, and best practices.

## Knowledge Tree

The knowledge base is built from 347 documents extracted from Isabl's source code, documentation, and API specifications. Browse the interactive visualization:

[**Explore the Knowledge Tree →**](https://juanesarango.github.io/isabl-mcp)

## Configuration

| Variable | Description | Default |
|----------|-------------|---------|
| `ISABL_API_URL` | Isabl API base URL | auto from `~/.isabl/settings.json` |
| `ISABL_API_TOKEN` | API authentication token | auto from `~/.isabl/settings.json` |
| `ISABL_VERIFY_SSL` | Verify SSL certificates | `true` |
| `ISABL_TIMEOUT` | HTTP timeout in seconds | `30` |

## Example Usage

#### Example Queries

1. Common queries with desired output format:

<img width="740" height="406" alt="Image" src="https://github.com/user-attachments/assets/43ce5f73-aa1f-4e98-9ce6-2ccc2cb250f8" />

2. Multi-step queries:

<img width="887" height="606" alt="Image" src="https://github.com/user-attachments/assets/95fcfa10-c9f0-4931-af12-3f548aa12a89" />
<img width="888" height="718" alt="Image" src="https://github.com/user-attachments/assets/668528e3-8d35-4733-80e2-bfd85e90f467" />

3. Help to write Isabl apps:

<img width="766" height="1323" alt="Image" src="https://github.com/user-attachments/assets/f5b7540f-6d01-4f07-a18e-7fe582af68a9" />

#### Example Commands

Browse available commands: `/isabl`

<img width="888" height="434" alt="Image" src="https://github.com/user-attachments/assets/561abe2d-466d-4cdd-b81c-887f57e010d0" />


```
/isabl:isabl-monitor-analyses check the status of RNA apps in project 455
```

<img width="886" height="826" alt="Image" src="https://github.com/user-attachments/assets/1db721d5-8019-4540-9b83-e488e588aec9" />
<img width="891" height="498" alt="Image" src="https://github.com/user-attachments/assets/88504c28-55e5-4e66-a063-2d3c67e5f731" />

## Development

```bash
cd mcp-server
uv sync --dev
uv run pytest
uv run ruff check isabl_mcp/  # lint
uv run mcp dev isabl_mcp/server.py  # test with MCP Inspector
uv run isabl-mcp           # start server locally
```

### Contributing

1. Add tools in `mcp-server/isabl_mcp/tools/`, register in `server.py`, add tests
2. Add skills as `skills/isabl-*.md` (YAML frontmatter + workflow steps)
3. Use `ruff` for linting, type hints for Python
4. Submit a PR

## Related

- [Isabl Documentation](https://docs.isabl.io)
- [isabl_cli](https://github.com/papaemmelab/isabl_cli) — Python SDK
- [Isabl Paper](https://link.springer.com/article/10.1186/s12859-020-03879-7)

## License

MIT

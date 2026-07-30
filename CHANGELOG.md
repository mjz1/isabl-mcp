# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## About

Isabl MCP Server provides 11 MCP tools and 8 prompts for the Isabl genomics platform. Claude Code skills (slash commands) are bundled via the plugin install.

## [0.2.1] - 2026-07-29

### Fixed

- Server failed to start with `ModuleNotFoundError: No module named 'mcp.server.fastmcp'`.
  The `mcp>=1.0.0` requirement let fresh installs resolve `mcp` 2.0.0, which renamed
  `mcp.server.fastmcp.FastMCP` to `mcp.server.mcpserver.MCPServer` and moved the prompt
  message types with it. Every module in `isabl_mcp` (server, prompts, all four tool
  modules) imported the old path, so any install resolving without `mcp-server/uv.lock`
  — `uvx isabl-mcp`, and therefore the Claude Code plugin, the Cursor/Codex configs, and
  CI's own `uv pip install -e ".[dev]"` — exited on startup.

- Token discovery only read the post-2025 `~/.isabl/settings.json` layout, breaking every
  login performed before it. `isabl_cli` stored credentials flat — `{"api_token": "..."}` —
  from 2018 until [papaemmelab/isabl_cli#82][cli-82] (2025-12-19) moved them under an
  API-URL key (`{"<api_url>": {"api_token": "..."}}`). `_resolve_token()` recognised only
  the new layout, so anyone whose `settings.json` was written by a pre-December-2025
  `isabl login` resolved to no token: requests went out with no `Authorization` header and
  every API-backed tool failed with a bare `401 Unauthorized`. The offline tools
  (`search_knowledge`, the knowledge tree) kept working throughout, which makes the symptom
  read as the Isabl instance rejecting a good token rather than as a token never being
  sent. Both layouts are now accepted, the newer per-URL entry winning when both are
  present, and startup warns — naming both layouts — when no token resolves at all.

[cli-82]: https://github.com/papaemmelab/isabl_cli/pull/82

### Added

- `isabl_mcp._compat`, a single import indirection exporting `MCPServer`, `Message`, and
  `UserMessage` from whichever `mcp` line is installed. The ergonomic API this package
  uses — construct with a name, `@tool()`, `@prompt()`, `run()` — is identical across
  1.x and 2.x, so no call sites changed beyond the imports and type annotations.
- CI now runs the matrix against both `mcp<2` and `mcp>=2,<3` on Python 3.10 and 3.13,
  and asserts the server actually constructs, so a future rename cannot pass unnoticed.

### Changed

- `mcp-server` and `knowledge` now require `mcp>=1.0.0,<3.0.0` — both lines are supported,
  with an upper bound so the next major cannot silently break installs.
- The plugin's `.mcp.json` runs the server from its own bundled source
  (`uvx --from ${CLAUDE_PLUGIN_ROOT}/mcp-server isabl-mcp`) instead of fetching
  `isabl-mcp` from PyPI. The plugin now always runs the code it shipped with, so a
  plugin install works immediately from git without waiting on a release.

### Notes

- `isabl-mcp` 0.2.0 and earlier remain incompatible with `mcp` 2.x; installing them
  needs an explicit `uvx --with "mcp<2" isabl-mcp`.

## [0.2.0] - 2026-04-01

### Added

- 3 knowledge base tools: `search_knowledge`, `get_knowledge_tree`, `get_knowledge_doc`
- Knowledge data (347 documents) bundled inside the pip package
- 8 MCP prompts for guided workflows (debug, query, write-app, etc.)
- Claude Code plugin manifest (`.claude-plugin/`, `.mcp.json`)
- Renamed plugin from `isabl-mcp` to `isabl`; skills use flat `/isabl-*` naming
- PyPI publish workflow (GitHub Actions, triggered on release)
- Auto-discovery of API URL and token from `~/.isabl/settings.json`
- Transparent pagination via `query_all()` with `max_results` cap
- Output formatting: `output_fields` projection, `output_format` (json/table/csv)
- Cursor one-click install badge (deeplink)

### Changed

- Server now exposes 11 tools + 8 prompts (up from 8 tools)
- README rewritten with MCP-server-first framing
- Project URLs updated to `juanesarango/isabl-mcp`

## [0.1.0] - 2026-02-02

### Added

- Initial release of Isabl Skills and MCP server
- 8 Claude Code skills for guided Isabl workflows:
  - `/isabl-query-data` - Query data from Isabl API
  - `/isabl-write-app` - Create new Isabl applications
  - `/isabl-monitor-analyses` - Track analysis status
  - `/isabl-debug-analysis` - Debug failed analyses
  - `/isabl-merge-results` - Aggregate results across analyses
  - `/isabl-submit-data` - Submit new sequencing data
  - `/isabl-project-report` - Generate project status reports
  - `/isabl-run-pipeline` - Run multiple apps as a pipeline
- MCP server with 8 tools for programmatic Isabl API access
- Consolidated install script for easy setup
- CI/CD pipeline configuration

### Changed

- Merged `search_apps` and `explain_app` tools into a single `get_apps` tool
- Removed application path configuration in favor of API-based app discovery
- Restructured repository to separate user-facing skills from development documentation

### Fixed

- Resolved CI/CD implementation issues
- Fixed skill code bugs for reliable operation
- Corrected MCP server implementation for proper tool registration and execution

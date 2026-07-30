"""Compatibility shim spanning the ``mcp`` 1.x and 2.x lines.

``mcp`` 2.0 renamed ``mcp.server.fastmcp.FastMCP`` to
``mcp.server.mcpserver.MCPServer`` and moved the prompt message types alongside
it. The ergonomic surface this package actually uses is unchanged between the two
lines -- constructing with a server name, the ``@tool()`` and ``@prompt()``
decorators, and ``run()`` -- so a single import indirection is enough to support
both.

Import ``MCPServer`` (the 2.x name) from here rather than reaching into ``mcp``
directly, so there is exactly one place to touch when the 1.x line is dropped.
"""

try:  # mcp >= 2.0
    from mcp.server.mcpserver import MCPServer
    from mcp.server.mcpserver.prompts.base import Message, UserMessage
except ImportError:  # mcp 1.x
    from mcp.server.fastmcp import FastMCP as MCPServer
    from mcp.server.fastmcp.prompts.base import Message, UserMessage

__all__ = ["MCPServer", "Message", "UserMessage"]

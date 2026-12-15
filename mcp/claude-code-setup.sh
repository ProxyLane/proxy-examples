#!/usr/bin/env bash
set -euo pipefail

# Register ProxyLane's OAuth 2.1 Streamable HTTP MCP server in Claude Code or Codex.
# No API keys or proxy credentials are passed on the command line; authentication
# opens a browser sign-in window when you run /mcp (Claude Code) or codex mcp login.

MCP_NAME="${MCP_NAME:-proxylane}"
MCP_URL="https://proxylane.dev/mcp"

if command -v claude >/dev/null 2>&1; then
  claude mcp add --scope user --transport http "$MCP_NAME" "$MCP_URL"
  printf 'Added %s (%s) to Claude Code.\n' "$MCP_NAME" "$MCP_URL"
  printf 'Next: start claude, run /mcp, select %s, and approve OAuth access in your browser.\n' "$MCP_NAME"
elif command -v codex >/dev/null 2>&1; then
  codex mcp add "$MCP_NAME" --url "$MCP_URL"
  printf 'Added %s (%s) to Codex.\n' "$MCP_NAME" "$MCP_URL"
  printf 'Next: run "codex mcp login %s" to complete OAuth sign-in.\n' "$MCP_NAME"
else
  printf 'Neither claude nor codex CLI was found on PATH.\n' >&2
  printf 'Add this Streamable HTTP endpoint in your MCP client: %s\n' "$MCP_URL" >&2
  exit 1
fi

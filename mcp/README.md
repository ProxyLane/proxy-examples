# MCP templates for AI coding agents

[![ProxyLane MCP connector](https://glama.ai/mcp/connectors/dev.proxylane/proxylane/badges/score.svg)](https://glama.ai/mcp/connectors/dev.proxylane/proxylane)

Credential-free Model Context Protocol (MCP) configuration templates for pairing [ProxyLane MCP](https://proxylane.dev/mcp-access) (`https://proxylane.dev/mcp`) with browser tools in Claude Code, Codex, and Cursor.

- **Official MCP Registry manifest (`dev.proxylane/proxylane`):** [`server.json`](server.json)
- **One-command CLI registration helper:** [`claude-code-setup.sh`](claude-code-setup.sh)
- **Online schema & health inspector:** [ProxyLane on Glama MCP Connectors](https://glama.ai/mcp/connectors/dev.proxylane/proxylane) (browse tool definitions, quality score, and test online in [MCP Inspector](https://glama.ai/mcp/inspector))

## 1. Connect ProxyLane MCP (Streamable HTTP + OAuth 2.1)

ProxyLane's remote MCP server uses OAuth 2.1 with browser sign-in — no API keys or proxy passwords go into chat or Git files.

**Claude Code:**

```bash
claude mcp add --scope user --transport http proxylane https://proxylane.dev/mcp
```

Start `claude`, run `/mcp`, select `proxylane`, and click **Allow access** in the browser prompt.

**Codex:**

```bash
codex mcp add proxylane --url https://proxylane.dev/mcp && codex mcp login proxylane
```

Once connected, ask your agent to inspect balances (`get_account`), look up valid city codes (`residential_list_locations`), pre-check exit IP reputation (`residential_check_connection` with `ok: true` and `max_score: 25`), and export sticky or rotating sessions (`residential_create_connections`) or quote dedicated static IPs (`isp_list_products`, `isp_quote_order`, `isp_list_orders`).

## 2. Configure Playwright MCP

Two templates work together:

- [`playwright-mcp.json`](playwright-mcp.json) registers `proxylane` and [`@playwright/mcp`](https://github.com/microsoft/playwright-mcp) in your MCP client. Replace `<CONFIG_PATH>` with the absolute path of your filled config file.
- [`playwright-mcp-config.json`](playwright-mcp-config.json) holds the proxy connection. Replace `<PROXY_HOST>`, `<PROXY_PORT>`, `<PROXY_USERNAME>` and `<PROXY_PASSWORD>` with the values from your dashboard.

The login belongs in the config file. Environment variables such as `PROXY_USERNAME` are not read by Playwright MCP, so a proxy that needs a login answers 407.

- **Never commit filled credentials.** Copy the config template outside version control before filling it in, and restrict permissions (`chmod 600`).
- **Use the HTTP protocol for a login.** Chromium does not support a username and password for SOCKS5 proxies.

Verify routing by asking the agent to open `https://api.ipify.org?format=json` in Playwright MCP and comparing the returned exit IP against your direct connection.

## References

- [Turnkey MCP integration playbooks](https://proxylane.dev/integrations)
- [Proxy configuration generator](https://proxylane.dev/tools/proxy-config-generator)
- [How to use a proxy with Playwright MCP](https://proxylane.dev/blog/playwright-mcp-proxy)

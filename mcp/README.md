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

## 2. Configure Playwright MCP (`playwright-mcp.json`)

[`playwright-mcp.json`](playwright-mcp.json) is a starter template showing `proxylane` alongside [`@playwright/mcp`](https://github.com/microsoft/playwright-mcp) with `<PROXY_HOST>:<PROXY_PORT>` and environment variable placeholders (`${PROXY_USERNAME}`, `${PROXY_PASSWORD}`, `NO_PROXY`).

- **Never commit filled credentials.** Copy the template outside version control before substituting host, port, or credentials, and restrict permissions (`chmod 600`).
- **Keep `NO_PROXY` set to `localhost,127.0.0.1,::1`.** Local MCP stdio/HTTP bridges and CDP browser sockets must stay direct while target browser traffic exits through the proxy.
- **Authenticated HTTP/SOCKS5 proxies in Chromium:** Chromium ignores inline `username:password@` inside `--proxy-server`. For IP-allowlisted gateways, `--proxy-server=http://<PROXY_HOST>:<PROXY_PORT>` works directly. For username/password authentication, pass `--config <CONFIG_PATH>` pointing to a mode-`0600` JSON file outside Git with `browser.launchOptions.proxy` (`server`, `username`, `password`, `bypass`), as detailed in the [Playwright MCP proxy guide](https://proxylane.dev/blog/playwright-mcp-proxy).

```json
{
  "browser": {
    "launchOptions": {
      "proxy": {
        "server": "http://<PROXY_HOST>:<PROXY_PORT>",
        "username": "<PROXY_USERNAME>",
        "password": "<PROXY_PASSWORD>",
        "bypass": "localhost,127.0.0.1"
      }
    }
  }
}
```

Verify routing by asking the agent to open `https://api.ipify.org?format=json` in Playwright MCP and comparing the returned exit IP against your direct connection.

## References

- [Turnkey MCP integration playbooks](https://proxylane.dev/integrations)
- [Proxy configuration generator](https://proxylane.dev/tools/proxy-config-generator)
- [How to use a proxy with Playwright MCP](https://proxylane.dev/blog/playwright-mcp-proxy)

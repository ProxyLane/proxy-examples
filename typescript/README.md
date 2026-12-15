# TypeScript AI browser agent examples

Credential-free TypeScript starter for running AI browser agents locally through sticky residential or dedicated static Native ISP proxies.

| File | Stack | Key details | Full guide |
| --- | --- | --- | --- |
| [`stagehand_v3_proxy.ts`](stagehand_v3_proxy.ts) | `@browserbasehq/stagehand` (`env: "LOCAL"`) | Passes `localBrowserLaunchOptions.proxy` (`server`, `username`, `password`, `bypass`), disables non-proxied WebRTC UDP, and preserves `NO_PROXY=localhost,127.0.0.1,::1` so LLM API and CDP calls are not intercepted | [Stagehand TypeScript proxy guide](https://proxylane.dev/blog/stagehand-proxy-typescript) |

Run with `tsx` or compile with TypeScript after setting `PROXY_SERVER`, `PROXY_USERNAME`, and `PROXY_PASSWORD` in your shell:

```bash
export NO_PROXY="localhost,127.0.0.1,::1"
npx tsx typescript/stagehand_v3_proxy.ts
```

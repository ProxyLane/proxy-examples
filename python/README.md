# Python stealth & RAG proxy examples

Self-contained Python 3.10+ examples showing how to pair environment-driven HTTP(S) or SOCKS5 proxy credentials with modern TLS impersonation, stealth browsers, and RAG Markdown crawlers.

- Never commit real credentials; pass `PROXY_URL` or `PROXY_SERVER` / `PROXY_USERNAME` / `PROXY_PASSWORD` via shell environment variables.
- Every script refuses to overwrite an existing `--output` file.

| Script | Stack | Primary use case | Full guide |
| --- | --- | --- | --- |
| [`curl_cffi_ja4.py`](curl_cffi_ja4.py) | `curl_cffi` (`AsyncSession`) | Align Chrome JA4 TLS & HTTP/2 framing on lightweight HTTP/JSON requests | [JA4 TLS fingerprinting guide](https://proxylane.dev/blog/ja4-tls-fingerprinting-proxies) |
| [`camoufox_geoip.py`](camoufox_geoip.py) | `camoufox[geoip]` | C++-patched Firefox with automatic exit-IP timezone and locale matching | [Camoufox proxy guide](https://proxylane.dev/blog/camoufox-proxy-python) |
| [`patchright_stealth.py`](patchright_stealth.py) | `patchright` | CDP `Runtime.enable`-patched Chromium with WebRTC UDP leak protection | [Playwright stealth vs Patchright & Camoufox](https://proxylane.dev/blog/playwright-stealth-comparison) |
| [`scrapling_stealthy.py`](scrapling_stealthy.py) | `scrapling[fetchers]` | Adaptive `StealthyFetcher` with sticky or rotating residential proxy | [Scrapling integration playbook](https://proxylane.dev/integrations/scrapling) |
| [`crawl4ai_rag_markdown.py`](crawl4ai_rag_markdown.py) | `crawl4ai` | `AsyncWebCrawler` + `ProxyConfig` converting web pages to RAG Markdown | [Crawl4AI proxy rotation guide](https://proxylane.dev/blog/crawl4ai-proxy-rotation) |

Generate custom endpoint strings for sticky cities, sessions, or dedicated Native ISP proxies in the [ProxyLane Config Generator](https://proxylane.dev/tools/proxy-config-generator).

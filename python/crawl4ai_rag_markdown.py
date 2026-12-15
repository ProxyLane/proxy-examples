"""Crawl4AI RAG Markdown extraction example with ProxyConfig authentication.

Install:
  pip install crawl4ai && crawl4ai-setup

Environment variables:
  PROXY_SERVER    Proxy origin (e.g. http://<HOST>:<PORT>)
  PROXY_USERNAME  Proxy username (optional for IP-allowlisted gateways)
  PROXY_PASSWORD  Proxy password (optional for IP-allowlisted gateways)
  TARGET_URL      Permitted page URL to convert to RAG-ready Markdown

Guide: https://proxylane.dev/blog/crawl4ai-proxy-rotation
"""

from __future__ import annotations

import argparse
import asyncio
import json
import os
from pathlib import Path
import sys


async def crawl_markdown(target_url: str) -> dict:
    from crawl4ai import AsyncWebCrawler, BrowserConfig, CrawlerRunConfig, ProxyConfig

    server = os.environ.get("PROXY_SERVER", "").strip()
    if not server:
        raise ValueError("Set PROXY_SERVER in your environment (e.g. http://<HOST>:<PORT>).")

    proxy_cfg = ProxyConfig(
        server=server,
        username=os.environ.get("PROXY_USERNAME") or None,
        password=os.environ.get("PROXY_PASSWORD") or None,
    )
    browser_cfg = BrowserConfig(headless=True, proxy_config=proxy_cfg)
    run_cfg = CrawlerRunConfig()

    async with AsyncWebCrawler(config=browser_cfg) as crawler:
        result = await crawler.arun(url=target_url, config=run_cfg)
        markdown_text = getattr(result, "markdown", "") or ""
        return {
            "success": bool(result.success),
            "status_code": getattr(result, "status_code", None),
            "markdown_chars": len(str(markdown_text)),
            "markdown_preview": str(markdown_text)[:600],
        }


def main() -> int:
    parser = argparse.ArgumentParser(description="Extract Markdown with Crawl4AI through an authenticated proxy.")
    parser.add_argument("--target", default=os.environ.get("TARGET_URL", "https://example.com"))
    parser.add_argument("--output", help="Optional JSON output path (refuses overwrite).")
    args = parser.parse_args()

    if args.output and Path(args.output).exists():
        print(f"Refusing to overwrite existing file: {args.output}", file=sys.stderr)
        return 3

    try:
        payload = asyncio.run(crawl_markdown(args.target))
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 2

    rendered = json.dumps(payload, indent=2)
    if args.output:
        Path(args.output).write_text(rendered + "\n", encoding="utf-8")
    else:
        print(rendered)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

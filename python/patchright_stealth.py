"""Patchright (CDP Runtime.enable-patched Chromium) example with per-context proxy authentication.

Install:
  pip install patchright && patchright install chromium

Environment variables:
  PROXY_SERVER    Proxy origin (e.g. http://<HOST>:<PORT>)
  PROXY_USERNAME  Sticky residential or static ISP username
  PROXY_PASSWORD  Proxy password
   browser_timezone Optional IANA timezone matching exit IP (e.g. America/New_York)

Guide: https://proxylane.dev/blog/playwright-stealth-vs-camoufox-patchright
"""

from __future__ import annotations

import argparse
import asyncio
import json
import os
from pathlib import Path
import sys


def build_proxy() -> dict[str, str]:
    server = os.environ.get("PROXY_SERVER", "").strip()
    if not server:
        raise ValueError("Set PROXY_SERVER in your environment (e.g. http://<HOST>:<PORT>).")
    proxy: dict[str, str] = {"server": server, "bypass": "localhost,127.0.0.1"}
    if os.environ.get("PROXY_USERNAME"):
        proxy["username"] = os.environ["PROXY_USERNAME"]
    if os.environ.get("PROXY_PASSWORD"):
        proxy["password"] = os.environ["PROXY_PASSWORD"]
    return proxy


async def inspect_exit(target_url: str, timezone_id: str) -> dict:
    from patchright.async_api import async_playwright

    proxy = build_proxy()
    async with async_playwright() as p:
        browser = await p.chromium.launch(
            headless=True,
            args=["--webrtc-ip-handling-policy=disable_non_proxied_udp"],
        )
        context = await browser.new_context(proxy=proxy, timezone_id=timezone_id)
        page = await context.new_page()
        response = await page.goto(target_url, wait_until="domcontentloaded", timeout=30000)
        body = await page.inner_text("body")
        await browser.close()
        return {
            "status": response.status if response else None,
            "timezone_id": timezone_id,
            "body": body.strip(),
        }


def main() -> int:
    parser = argparse.ArgumentParser(description="Open a target URL in Patchright through an authenticated proxy.")
    parser.add_argument("--target", default=os.environ.get("TARGET_URL", "https://api.ipify.org?format=json"))
    parser.add_argument("--timezone", default=os.environ.get("BROWSER_TIMEZONE", "America/New_York"))
    parser.add_argument("--output", help="Optional JSON output file (refuses overwrite).")
    args = parser.parse_args()

    if args.output and Path(args.output).exists():
        print(f"Refusing to overwrite existing file: {args.output}", file=sys.stderr)
        return 3

    try:
        result = asyncio.run(inspect_exit(args.target, args.timezone))
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 2

    rendered = json.dumps(result, indent=2)
    if args.output:
        Path(args.output).write_text(rendered + "\n", encoding="utf-8")
    else:
        print(rendered)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

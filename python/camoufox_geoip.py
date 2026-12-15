"""Camoufox + GeoIP proxy example keeping timezone, locale, and WebRTC aligned with the exit IP.

Install:
  pip install "camoufox[geoip]" && python -m camoufox fetch

Environment variables:
  PROXY_SERVER    Proxy origin (e.g. http://<HOST>:<PORT>)
  PROXY_USERNAME  Proxy username (optional for IP-allowlisted gateways)
  PROXY_PASSWORD  Proxy password (optional for IP-allowlisted gateways)
  TARGET_URL      Optional target URL (defaults to https://api.ipify.org?format=json)

Guide: https://proxylane.dev/blog/camoufox-proxy-python
"""

from __future__ import annotations

import argparse
import asyncio
import json
import os
from pathlib import Path
import sys


def build_proxy_dict() -> dict[str, str]:
    server = os.environ.get("PROXY_SERVER", "").strip()
    if not server:
        raise ValueError("Set PROXY_SERVER in your environment (e.g. http://<HOST>:<PORT>).")
    proxy: dict[str, str] = {"server": server}
    username = os.environ.get("PROXY_USERNAME", "").strip()
    password = os.environ.get("PROXY_PASSWORD", "").strip()
    if username:
        proxy["username"] = username
    if password:
        proxy["password"] = password
    return proxy


async def run_session(target_url: str, proxy: dict[str, str]) -> dict:
    from camoufox.async_api import AsyncCamoufox

    async with AsyncCamoufox(headless=True, geoip=True, proxy=proxy) as browser:
        page = await browser.new_page()
        response = await page.goto(target_url, wait_until="domcontentloaded", timeout=30000)
        body_text = await page.inner_text("body")
        timezone = await page.evaluate("() => Intl.DateTimeFormat().resolvedOptions().timeZone")
        return {
            "status": response.status if response else None,
            "timezone": timezone,
            "body": body_text.strip(),
        }


def main() -> int:
    parser = argparse.ArgumentParser(description="Run Camoufox with geoip=True through an HTTP/SOCKS5 proxy.")
    parser.add_argument(
        "--target",
        default=os.environ.get("TARGET_URL", "https://api.ipify.org?format=json"),
        help="Permitted URL to open.",
    )
    parser.add_argument("--output", help="Optional JSON output path (refuses overwrite).")
    args = parser.parse_args()

    if args.output and Path(args.output).exists():
        print(f"Refusing to overwrite existing file: {args.output}", file=sys.stderr)
        return 3

    try:
        proxy = build_proxy_dict()
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 2

    result = asyncio.run(run_session(args.target, proxy))
    rendered = json.dumps(result, indent=2)
    if args.output:
        Path(args.output).write_text(rendered + "\n", encoding="utf-8")
    else:
        print(rendered)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

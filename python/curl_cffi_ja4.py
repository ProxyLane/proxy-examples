"""Minimal async curl_cffi example aligning Chrome JA4 TLS impersonation with a residential proxy.

Environment variables:
  PROXY_URL   Full proxy URL (e.g. http://<USER>:<PASS>@<HOST>:<PORT>)
  TARGET_URL  Optional JSON endpoint to inspect (defaults to https://api.ipify.org?format=json)

Guide: https://proxylane.dev/blog/ja4-tls-fingerprinting-proxies
"""

from __future__ import annotations

import argparse
import asyncio
import json
import os
from pathlib import Path
import sys


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Fetch a JSON endpoint via curl_cffi Chrome impersonation.")
    parser.add_argument(
        "--target",
        default=os.environ.get("TARGET_URL", "https://api.ipify.org?format=json"),
        help="Permitted JSON URL to fetch.",
    )
    parser.add_argument(
        "--impersonate",
        default="chrome",
        help="Browser TLS/HTTP2 profile for curl_cffi (default: chrome).",
    )
    parser.add_argument(
        "--output",
        help="Optional JSON file path to write the response metadata (refuses to overwrite existing files).",
    )
    return parser.parse_args()


async def fetch_json(target: str, proxy_url: str, impersonate: str) -> dict:
    from curl_cffi.requests import AsyncSession

    async with AsyncSession(impersonate=impersonate, proxy=proxy_url) as session:
        response = await session.get(target, timeout=25)
        response.raise_for_status()
        return {
            "status_code": response.status_code,
            "http_version": response.http_version,
            "impersonate": impersonate,
            "payload": response.json(),
        }


def main() -> int:
    args = parse_args()
    proxy_url = os.environ.get("PROXY_URL", "").strip()
    if not proxy_url:
        print("Set PROXY_URL in your environment (scheme://user:password@host:port).", file=sys.stderr)
        return 2

    if args.output:
        out_path = Path(args.output)
        if out_path.exists():
            print(f"Refusing to overwrite existing file: {out_path}", file=sys.stderr)
            return 3

    result = asyncio.run(fetch_json(args.target, proxy_url, args.impersonate))
    rendered = json.dumps(result, indent=2)
    if args.output:
        Path(args.output).write_text(rendered + "\n", encoding="utf-8")
    else:
        print(rendered)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

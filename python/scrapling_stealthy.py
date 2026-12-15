"""Scrapling StealthyFetcher example routing requests through a sticky or rotating proxy.

Install:
  pip install "scrapling[fetchers]" && scrapling install

Environment variables:
  PROXY_URL   Full proxy URL (e.g. http://<USER>:<PASS>@<HOST>:<PORT>)
  TARGET_URL  Optional target URL (defaults to https://api.ipify.org?format=json)

Guide: https://proxylane.dev/integrations/scrapling
"""

from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import sys


def main() -> int:
    parser = argparse.ArgumentParser(description="Fetch a page with Scrapling StealthyFetcher via PROXY_URL.")
    parser.add_argument("--target", default=os.environ.get("TARGET_URL", "https://api.ipify.org?format=json"))
    parser.add_argument("--output", help="Optional JSON output path (refuses overwrite).")
    args = parser.parse_args()

    proxy_url = os.environ.get("PROXY_URL", "").strip()
    if not proxy_url:
        print("Set PROXY_URL in your environment (scheme://user:password@host:port).", file=sys.stderr)
        return 2

    if args.output and Path(args.output).exists():
        print(f"Refusing to overwrite existing file: {args.output}", file=sys.stderr)
        return 3

    from scrapling.fetchers import StealthyFetcher

    page = StealthyFetcher.fetch(args.target, headless=True, proxy=proxy_url)
    result = {
        "status": page.status,
        "text_preview": page.get_all_text(ignore_tags=("script", "style"))[:500].strip(),
    }
    rendered = json.dumps(result, indent=2)
    if args.output:
        Path(args.output).write_text(rendered + "\n", encoding="utf-8")
    else:
        print(rendered)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

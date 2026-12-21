#!/usr/bin/env python3
"""Submit all canonical URLs from sitemap.xml to IndexNow."""
from __future__ import annotations

import argparse
import json
import sys
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPT_DIR))
from build_site import BASE_URL, INDEXNOW_KEY  # noqa: E402

ROOT = SCRIPT_DIR.parent
SITEMAP_PATH = ROOT / "sitemap.xml"
INDEXNOW_ENDPOINT = "https://api.indexnow.org/indexnow"
SITEMAP_NS = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}


def load_sitemap_urls(path: Path = SITEMAP_PATH) -> list[str]:
    tree = ET.parse(path)
    urls = [
        loc.text.strip()
        for loc in tree.findall(".//sm:url/sm:loc", SITEMAP_NS)
        if loc.text and loc.text.strip()
    ]
    if not urls:
        raise ValueError(f"No <loc> URLs found in {path}")
    return urls


def verify_key_file(key_location: str) -> None:
    req = urllib.request.Request(key_location, headers={"User-Agent": "ChromaLilt-IndexNow/1.0"})
    with urllib.request.urlopen(req, timeout=20) as resp:
        status = resp.status
        body = resp.read().decode("utf-8", errors="replace").strip()
    if status != 200:
        raise RuntimeError(f"Key file {key_location} returned HTTP {status}")
    if body != INDEXNOW_KEY:
        raise RuntimeError(
            f"Key file {key_location} content mismatch (expected {INDEXNOW_KEY!r}, got {body!r})"
        )
    print(f"Verified key file: {key_location} (HTTP {status})")


def submit_urls(urls: list[str], endpoint: str = INDEXNOW_ENDPOINT) -> int:
    parsed = urllib.parse.urlparse(BASE_URL)
    host = parsed.netloc
    key_location = f"{BASE_URL}/{INDEXNOW_KEY}.txt"
    payload = {
        "host": host,
        "key": INDEXNOW_KEY,
        "keyLocation": key_location,
        "urlList": urls,
    }
    data = json.dumps(payload, ensure_ascii=False).encode("utf-8")
    req = urllib.request.Request(
        endpoint,
        data=data,
        method="POST",
        headers={
            "Content-Type": "application/json; charset=utf-8",
            "User-Agent": "ChromaLilt-IndexNow/1.0",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            status = resp.status
            body = resp.read().decode("utf-8", errors="replace").strip()
    except urllib.error.HTTPError as exc:
        status = exc.code
        body = exc.read().decode("utf-8", errors="replace").strip()
        print(f"Endpoint: {endpoint}")
        print(f"HTTP Status: {status}")
        print(f"URL Count: {len(urls)}")
        print(f"Response: {body}")
        return 1

    print(f"Endpoint: {endpoint}")
    print(f"HTTP Status: {status}")
    print(f"URL Count: {len(urls)}")
    print(f"Response: {body or '(empty)'}")
    return 0 if status in (200, 202) else 1


def main() -> int:
    parser = argparse.ArgumentParser(description="Submit sitemap.xml URLs to IndexNow.")
    parser.add_argument("--dry-run", action="store_true", help="Print payload without sending.")
    parser.add_argument("--skip-verify", action="store_true", help="Skip live key file check.")
    args = parser.parse_args()

    urls = load_sitemap_urls()
    key_location = f"{BASE_URL}/{INDEXNOW_KEY}.txt"
    host = urllib.parse.urlparse(BASE_URL).netloc

    if args.dry_run:
        payload = {
            "host": host,
            "key": INDEXNOW_KEY,
            "keyLocation": key_location,
            "urlList": urls,
        }
        print(f"Dry run — endpoint: {INDEXNOW_ENDPOINT} ({len(urls)} URLs)")
        print(json.dumps(payload, indent=2, ensure_ascii=False))
        return 0

    if not args.skip_verify:
        verify_key_file(key_location)

    return submit_urls(urls)


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Copy the static site and stamp local assets with a deploy version.

Source files stay unversioned so index.html still opens locally. The GitHub
Pages workflow runs this script and uploads the stamped artifact.
"""

from __future__ import annotations

import argparse
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PUBLIC_FILES = ("index.html", "styles.css", "favicon.svg")
PUBLIC_DIRS = ("assets", "fonts")

CACHE_META = """  <meta http-equiv="Cache-Control" content="no-cache, must-revalidate">
  <meta http-equiv="Pragma" content="no-cache">
  <meta http-equiv="Expires" content="0">
"""

HTML_URL_RE = re.compile(
    r"""(?P<attr>\b(?:href|src)\s*=\s*)(?P<quote>["'])"""
    r"""(?P<url>(?!https?:|//|#|mailto:|data:)[^"'?#]+)"""
    r"""(?:\?[^"']*)?(?P<frag>#[^"']*)?(?P=quote)""",
    re.IGNORECASE,
)

CSS_URL_RE = re.compile(
    r"""url\(\s*(?P<quote>["']?)"""
    r"""(?P<url>(?!https?:|//|data:)[^"'()?#]+)"""
    r"""(?:\?[^"')]*)?(?P<frag>#[^"')]*)?(?P=quote)\s*\)""",
    re.IGNORECASE,
)

ASSET_SUFFIXES = {
    ".css",
    ".js",
    ".jpg",
    ".jpeg",
    ".png",
    ".gif",
    ".webp",
    ".svg",
    ".ico",
    ".woff",
    ".woff2",
    ".ttf",
    ".otf",
}


def short_sha() -> str:
    result = subprocess.run(
        ["git", "rev-parse", "--short=7", "HEAD"],
        cwd=ROOT,
        check=True,
        capture_output=True,
        text=True,
    )
    return result.stdout.strip()


def is_local_asset(url: str) -> bool:
    path = Path(url)
    return path.suffix.lower() in ASSET_SUFFIXES


def stamp_url(url: str, version: str, fragment: str | None) -> str:
    return f"{url}?v={version}{fragment or ''}"


def stamp_html(text: str, version: str) -> str:
    def replace(match: re.Match[str]) -> str:
        url = match.group("url")
        if not is_local_asset(url):
            return match.group(0)
        quote = match.group("quote")
        stamped = stamp_url(url, version, match.group("frag"))
        return f"{match.group('attr')}{quote}{stamped}{quote}"

    return HTML_URL_RE.sub(replace, text)


def stamp_css(text: str, version: str) -> str:
    def replace(match: re.Match[str]) -> str:
        url = match.group("url")
        if not is_local_asset(url):
            return match.group(0)
        quote = match.group("quote")
        stamped = stamp_url(url, version, match.group("frag"))
        return f"url({quote}{stamped}{quote})"

    return CSS_URL_RE.sub(replace, text)


def ensure_cache_meta(html: str) -> str:
    if 'http-equiv="Cache-Control"' in html:
        return html
    needle = '<meta name="viewport" content="width=device-width, initial-scale=1">'
    if needle not in html:
        raise SystemExit("index.html is missing the viewport meta tag")
    return html.replace(needle, needle + "\n" + CACHE_META.rstrip("\n"), 1)


def copy_site(destination: Path) -> None:
    if destination.exists():
        shutil.rmtree(destination)
    destination.mkdir(parents=True)

    for name in PUBLIC_FILES:
        source = ROOT / name
        if not source.is_file():
            raise SystemExit(f"missing public file: {name}")
        shutil.copy2(source, destination / name)

    for name in PUBLIC_DIRS:
        source = ROOT / name
        if not source.is_dir():
            raise SystemExit(f"missing public directory: {name}")
        shutil.copytree(source, destination / name)


def build(destination: Path, version: str) -> None:
    copy_site(destination)

    html_path = destination / "index.html"
    css_path = destination / "styles.css"

    html = html_path.read_text(encoding="utf-8")
    html = ensure_cache_meta(html)
    html = stamp_html(html, version)
    html_path.write_text(html, encoding="utf-8")

    css = css_path.read_text(encoding="utf-8")
    css_path.write_text(stamp_css(css, version), encoding="utf-8")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--out",
        required=True,
        type=Path,
        help="Directory that will receive the stamped Pages artifact",
    )
    parser.add_argument(
        "--version",
        default="",
        help="Cache-busting version. Defaults to the short git SHA.",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    version = args.version.strip() or short_sha()
    if not re.fullmatch(r"[A-Za-z0-9._-]+", version):
        raise SystemExit(f"invalid cache-busting version: {version}")

    destination = args.out.expanduser().resolve()
    if destination == ROOT:
        raise SystemExit("refusing to stamp the repository working tree")

    build(destination, version)
    print(f"Stamped {destination} with v={version}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

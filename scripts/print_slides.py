"""Print rendered reveal.js slides to PDF using the installed Google Chrome.

Usage:
    python scripts/print_slides.py _site/lectures/L01-.../L01-slides.html _release/L01/IT590_L01_slides.pdf

Waits until reveal.js has built its print layout (one .pdf-page per slide) and all web fonts
are loaded, then prints with the page size reveal.js asks for.
"""

import sys
from pathlib import Path

from playwright.sync_api import sync_playwright


def main(html_path: str, pdf_path: str) -> None:
    url = Path(html_path).resolve().as_uri() + "?print-pdf"
    Path(pdf_path).parent.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch(channel="chrome")
        page = browser.new_page()
        page.goto(url, wait_until="networkidle")
        page.wait_for_selector(".pdf-page", state="attached", timeout=60_000)
        page.evaluate("document.fonts.ready")
        page.wait_for_timeout(1500)
        n_pages = page.evaluate("document.querySelectorAll('.pdf-page').length")
        page.pdf(path=pdf_path, prefer_css_page_size=True, print_background=True)
        browser.close()
    print(f"{pdf_path}: {n_pages} slides")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])

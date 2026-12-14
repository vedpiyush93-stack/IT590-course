"""Print a rendered HTML page (the readable copy of a notebook) to PDF with Google Chrome.

Usage:
    python scripts/print_page.py _site/lectures/L01-.../L01-notebook.html _release/L01/IT590_L01_notebook.pdf

Opens every collapsed callout (answers) first, so the PDF shows them, then prints A4.
"""

import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

EXPAND = """
document.querySelectorAll('.callout-collapse').forEach(el => el.classList.add('show'));
document.querySelectorAll('details').forEach(el => el.open = true);
"""


def main(html_path: str, pdf_path: str) -> None:
    Path(pdf_path).parent.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch(channel="chrome")
        page = browser.new_page()
        page.goto(Path(html_path).resolve().as_uri(), wait_until="networkidle")
        page.evaluate(EXPAND)
        page.evaluate("document.fonts.ready")
        page.wait_for_timeout(1000)
        page.pdf(path=pdf_path, format="A4", print_background=True,
                 margin={"top": "16mm", "bottom": "16mm", "left": "14mm", "right": "14mm"})
        browser.close()
    print(f"wrote {pdf_path}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])

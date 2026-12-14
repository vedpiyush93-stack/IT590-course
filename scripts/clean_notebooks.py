"""Quarto post-render step: turn rendered notebooks into clean student notebooks.

- Replace the kernelspec (which records a local path) with the generic Python 3 kernel,
  so the notebook opens cleanly in Colab or any Jupyter install.
- Remove all outputs and execution counts: students run the notebook live in class
  (decision #25). The numbers quoted in the text are filled in at render time.
- Cells that start with "#@title" (setup and plotting code) become Colab forms: one title line
  with a run button, code hidden until clicked. Only the code worth teaching stays in view.
- Make callouts look right in Colab and Jupyter, which do not know Quarto callouts:
  * a callout titled "Answer" becomes a collapsed <details> block;
  * a callout with only a title (a takeaway) becomes a large bold heading inside a quote.
"""

import json
import os
import re
from pathlib import Path

GENERIC_KERNEL = {"name": "python3", "display_name": "Python 3", "language": "python"}
BOLD_ONLY = re.compile(r"^\*\*(.+)\*\*$", re.S)


def output_notebooks():
    listed = os.environ.get("QUARTO_PROJECT_OUTPUT_FILES", "")
    files = [Path(p) for p in listed.splitlines() if p.endswith(".ipynb")]
    if files:
        return files
    out_dir = Path(os.environ.get("QUARTO_PROJECT_OUTPUT_DIR", "_site"))
    return sorted(out_dir.rglob("*.ipynb"))


def unquote(lines):
    return [re.sub(r"^> ?", "", line) for line in lines]


def convert_quote(lines):
    """Rewrite one blockquote (a rendered callout) for Colab/Jupyter."""
    body = unquote(lines)
    text = "\n".join(body).strip()
    paragraphs = re.split(r"\n\s*\n", text)
    first = paragraphs[0].strip()
    if first in ("**Answer**", "**Answers**"):
        inner = "\n\n".join(paragraphs[1:])
        return ["<details><summary><b>Show the answer</b></summary>", "", inner, "", "</details>"]
    if len(paragraphs) == 1 and BOLD_ONLY.match(first):
        heading = " ".join(BOLD_ONLY.match(first).group(1).split())
        return [f"> ### {heading}"]
    return lines


def convert_markdown(source):
    out, quote = [], []
    for line in source.split("\n"):
        if line.startswith(">"):
            quote.append(line)
            continue
        if quote:
            out.extend(convert_quote(quote))
            quote = []
        out.append(line)
    if quote:
        out.extend(convert_quote(quote))
    return "\n".join(out)


def clean(path):
    nb = json.loads(path.read_text())
    nb.setdefault("metadata", {})["kernelspec"] = GENERIC_KERNEL
    nb["metadata"].pop("widgets", None)
    for cell in nb.get("cells", []):
        if cell.get("cell_type") == "code":
            cell["execution_count"] = None
            cell["outputs"] = []
            src = "".join(cell["source"]) if isinstance(cell["source"], list) else cell["source"]
            if src.lstrip().startswith("#@title"):
                # Colab shows the title with a run button and hides the code until clicked.
                cell.setdefault("metadata", {})["cellView"] = "form"
        elif cell.get("cell_type") == "markdown":
            src = "".join(cell["source"]) if isinstance(cell["source"], list) else cell["source"]
            new = convert_markdown(src)
            cell["source"] = new.splitlines(keepends=True)
    path.write_text(json.dumps(nb, indent=1, ensure_ascii=False) + "\n")
    print(f"cleaned {path}")


if __name__ == "__main__":
    for nb_path in output_notebooks():
        if nb_path.exists():
            clean(nb_path)

"""Quarto post-render step: make rendered notebooks portable for students.

- Replace the kernelspec (which records a local path) with the generic Python 3 kernel,
  so the notebook opens cleanly in Colab or any Jupyter install.
- Drop execution counts so the notebook looks freshly prepared.
"""

import json
import os
from pathlib import Path

GENERIC_KERNEL = {"name": "python3", "display_name": "Python 3", "language": "python"}


def output_notebooks():
    listed = os.environ.get("QUARTO_PROJECT_OUTPUT_FILES", "")
    files = [Path(p) for p in listed.splitlines() if p.endswith(".ipynb")]
    if files:
        return files
    out_dir = Path(os.environ.get("QUARTO_PROJECT_OUTPUT_DIR", "_site"))
    return sorted(out_dir.rglob("*.ipynb"))


for path in output_notebooks():
    if not path.exists():
        continue
    nb = json.loads(path.read_text())
    nb.setdefault("metadata", {})["kernelspec"] = GENERIC_KERNEL
    nb["metadata"].pop("widgets", None)
    for cell in nb.get("cells", []):
        if cell.get("cell_type") == "code":
            cell["execution_count"] = None
            for out in cell.get("outputs", []):
                if "execution_count" in out:
                    out["execution_count"] = None
    path.write_text(json.dumps(nb, indent=1, ensure_ascii=False) + "\n")
    print(f"cleaned {path}")

# IT590 Advanced Statistical Tools for Data Science

Dhirubhai Ambani University (DAU), Winter 2026-27. Instructor: Ved Piyush.

This repository holds the code and sources for the course: lecture slides, handouts, notebooks,
tutorial sheets and datasets. Announcements, releases and tutorial work happen on **Google
Classroom**; this repository is where the material is built and versioned.

## What's here

| Folder | Contents |
|---|---|
| `lectures/` | One folder per lecture. Each `.qmd` file renders to slides, an HTML/PDF handout and a notebook. |
| `tutorials/` | Tutorial sheets and starter notebooks. |
| `data/` | Datasets used in class, with provenance and licences in [`data/README.md`](data/README.md). |
| `references.bib` | Every source cited in the material. All of them are free to read. |
| `scripts/` | Build helpers: notebook clean-up and slide printing. |

## Running a notebook

- **Colab:** open the notebook from Google Classroom and choose *Open with → Google Colaboratory*.
  The data download automatically.
- **Your own laptop:** Python 3.11 or newer, then

  ```bash
  python -m venv .venv && source .venv/bin/activate
  pip install -r requirements.txt
  jupyter lab
  ```

## Building the material (instructor)

Needs [Quarto](https://quarto.org) 1.11 or newer.

```bash
uv venv .venv --python 3.12 && uv pip install --python .venv/bin/python -r requirements.txt -r requirements-build.txt
.venv/bin/python -m ipykernel install --user --name it590      # kernel used by the .qmd files
export QUARTO_PYTHON=$PWD/.venv/bin/python
quarto render lectures/L01-explain-predict-least-squares/L01.qmd   # slides, handouts, notebook → _site/
.venv/bin/python -m playwright install chromium || true          # only if Google Chrome is not installed
.venv/bin/python scripts/print_slides.py _site/lectures/L01-explain-predict-least-squares/L01-slides.html _release/L01/IT590_L01_slides.pdf
```

## Sources

Every slide cites its source with section and page. The main book is *An Introduction to
Statistical Learning with Applications in Python* (James, Witten, Hastie, Tibshirani and Taylor,
2023), free at <https://www.statlearning.com/>. Datasets are redistributed under CC BY 4.0 with
attribution; see `data/README.md`.

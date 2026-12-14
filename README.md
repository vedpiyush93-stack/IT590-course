# IT590 Advanced Statistical Tools for Data Science

Dhirubhai Ambani University (DAU), Winter 2026-27. Instructor: Ved Piyush.

This repository holds the code and sources for the course: lecture notebooks, tutorial sheets and
datasets. Announcements, releases and tutorial work happen on **Google
Classroom**; this repository is where the material is built and versioned.

## What's here

| Folder | Contents |
|---|---|
| `notebooks/` | Lecture notebooks, taught live. Open them in VS Code or Jupyter. |
| `it590/` | Small helper package the notebooks import: course plot style, data loaders, one module of plots per lecture. |
| `lectures/` | One folder per lecture. Each `.qmd` file is the source of the notebook and of a readable HTML/PDF copy. |
| `tutorials/` | Tutorial sheets and starter notebooks. |
| `data/` | Datasets used in class, with provenance and licences in [`data/README.md`](data/README.md). |
| `references.bib` | Every source cited in the material. All of them are free to read. |
| `scripts/` | Build helpers: notebook clean-up and printing pages to PDF. |

## Running a notebook

Python 3.11 or newer. From this folder:

```bash
python -m venv .venv && source .venv/bin/activate
pip install -e . jupyter          # the it590 helpers plus numpy, pandas, plotly, statsmodels
```

Then open a notebook in `notebooks/` in VS Code (or `jupyter lab`) and pick that environment.

## Building the material (instructor)

Needs [Quarto](https://quarto.org) 1.11 or newer.

```bash
uv venv .venv --python 3.12 && uv pip install --python .venv/bin/python -r requirements.txt -r requirements-build.txt
.venv/bin/python -m ipykernel install --user --name it590      # kernel used by the .qmd files
export QUARTO_PYTHON=$PWD/.venv/bin/python
quarto render lectures/L01-explain-predict-least-squares/L01.qmd   # notebook + readable HTML → _site/
cp _site/lectures/L01-explain-predict-least-squares/L01-notebook.ipynb notebooks/IT590_L01.ipynb
.venv/bin/python scripts/print_page.py _site/lectures/L01-explain-predict-least-squares/L01-notebook.html \
    _release/L01/IT590_L01_readable.pdf                         # needs Google Chrome
```

## Sources

Every slide cites its source with section and page. The main book is *An Introduction to
Statistical Learning with Applications in Python* (James, Witten, Hastie, Tibshirani and Taylor,
2023), free at <https://www.statlearning.com/>. Datasets are redistributed under CC BY 4.0 with
attribution; see `data/README.md`.

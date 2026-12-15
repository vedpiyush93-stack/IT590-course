# IT590 Advanced Statistical Tools for Data Science

Dhirubhai Ambani University (DAU), Winter 2026-27. Instructor: Ved Piyush.

Lecture and tutorial notebooks. Each module has its own folder, and each lecture is one notebook,
self-contained: all its code is inside it, and it downloads its data from the original source.
Announcements and releases happen on Google Classroom.

| Module | Folder | Notebooks |
|---|---|---|
| 1 · Regression, done properly | [`M1_Regression/`](M1_Regression/) | [L01 · Regression as the workhorse (1 of 2)](M1_Regression/L01_least_squares.ipynb) |

## Running a notebook

Python 3.11 or newer. From this folder:

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
```

Open a notebook in VS Code (or `jupyter lab`), pick that environment and run all cells. Each notebook
downloads its data, so you need internet access.

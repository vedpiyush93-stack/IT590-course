"""Course look for Plotly: big type, light grid, colour-blind-safe colours."""

import pandas as pd
import plotly.graph_objects as go
import plotly.io as pio
from IPython.display import Markdown

# Validated colour-blind-safe series colours (all three pairs pass) and neutral inks.
BLUE, ORANGE, AQUA = "#257de0", "#f47230", "#00b894"
GREY, INK, INK2 = "#c2c2c2", "#191919", "#666666"
TEMP_SCALE = [[0, "#1757ac"], [0.5, "#a8a8a8"], [1, "#dc3c3d"]]  # cold - mild - hot

_axis = dict(gridcolor="#e7e7e7", linecolor=GREY, zeroline=False, title_font_color=INK2,
             automargin=True)
pio.templates["it590"] = go.layout.Template(layout=dict(
    font=dict(family="system-ui, -apple-system, Segoe UI, Roboto, Arial", size=16, color=INK),
    title=dict(font=dict(size=21), x=0, xanchor="left"),
    colorway=[BLUE, ORANGE, AQUA], plot_bgcolor="white", paper_bgcolor="white",
    xaxis=_axis, yaxis=_axis, margin=dict(l=70, r=30, t=80, b=60), height=440,
    hoverlabel=dict(font_size=15)))
pio.templates.default = "it590"


def table(df: pd.DataFrame, fmt: dict) -> Markdown:
    """Show a small DataFrame as a clean table; fmt maps column -> format string."""
    out = df.copy()
    for col, f in fmt.items():
        out[col] = out[col].map(f.format)
    head = "| " + " | ".join([out.index.name or ""] + list(out.columns)) + " |"
    rule = "|" + "|".join([":--"] + ["--:"] * len(out.columns)) + "|"
    rows = ["| " + " | ".join([str(i), *map(str, r)]) + " |" for i, r in out.iterrows()]
    return Markdown("\n".join([head, rule, *rows]))


MARGIN = dict(l=70, r=30, t=80, b=60)


def show(fig) -> None:
    """Show a figure with the course margins (set per figure, so no tool can override them)."""
    fig.update_layout(margin=MARGIN)
    fig.show()

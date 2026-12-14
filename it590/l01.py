"""Plot and table helpers for Lecture 1 (Two jobs for one regression).

Each helper draws one figure or table, so the notebook stays one line per idea.
Models passed in are statsmodels formula fits; their data come from `model.model.data.frame`.
"""

import numpy as np
import pandas as pd
import plotly.graph_objects as go
import statsmodels.formula.api as smf
from plotly.subplots import make_subplots
from statsmodels.stats.outliers_influence import variance_inflation_factor

from it590.style import AQUA, BLUE, GREY, INK, INK2, ORANGE, TEMP_SCALE, show, table

HALVES = {}  # slopes from the last fig_halves() call, by model label


def fig_rentals(df):
    """Daily rentals over two years, coloured by temperature."""
    fig = go.Figure(go.Scatter(
        x=df["date"], y=df["rentals"], mode="markers", customdata=df["temp_c"],
        marker=dict(size=7, color=df["temp_c"], colorscale=TEMP_SCALE, colorbar=dict(title="°C")),
        hovertemplate="%{x|%d %b %Y}<br>%{y:,} rentals<br>%{customdata} °C<extra></extra>"))
    fig.update_layout(title="<b>Busy summers, quiet winters, and a busier 2012</b>",
                      yaxis_title="rentals per day")
    show(fig)


def slope_slider(df, start=60):
    """Drag the slope; the line pivots around the average day. Shows residuals and RSS."""
    x, y = df["temp_c"].to_numpy(), df["rentals"].to_numpy()
    xbar, ybar = x.mean(), y.mean()
    slopes = list(range(0, 340, 20))
    rss = [float(((y - ybar - b * (x - xbar)) ** 2).sum() / 1e6) for b in slopes]
    pick = np.random.default_rng(1).choice(len(x), 25, replace=False)
    ends = [float(x.min()), float(x.max())]

    def gaps(b):  # vertical residual segments for 25 days, separated by None
        gx, gy = [], []
        for i in pick:
            gx += [float(x[i]), float(x[i]), None]
            gy += [float(y[i]), float(ybar + b * (x[i] - xbar)), None]
        return gx, gy

    def line(b):
        return [float(ybar + b * (e - xbar)) for e in ends]

    fig = make_subplots(rows=1, cols=2, column_widths=[0.6, 0.4], horizontal_spacing=0.1,
                        subplot_titles=("<b>Your line</b>", "<b>RSS (millions) for each slope</b>"))
    gx, gy = gaps(start)
    k0 = slopes.index(start)
    fig.add_scatter(x=x, y=y, mode="markers", marker=dict(color=GREY, size=6), hoverinfo="skip")
    fig.add_scatter(x=gx, y=gy, mode="lines", line=dict(color=ORANGE, width=2), hoverinfo="skip")
    fig.add_scatter(x=ends, y=line(start), mode="lines", line=dict(color=BLUE, width=4),
                    hoverinfo="skip")
    fig.add_scatter(x=slopes, y=rss, mode="lines", line=dict(color=GREY, width=3), row=1, col=2,
                    hovertemplate="slope %{x}: RSS %{y:,.0f} million<extra></extra>")
    fig.add_scatter(x=[start], y=[rss[k0]], mode="markers", row=1, col=2, hoverinfo="skip",
                    marker=dict(color=BLUE, size=18, line=dict(color="white", width=2)))
    steps = []
    for b, r in zip(slopes, rss):
        gx, gy = gaps(b)
        steps.append(dict(method="restyle", label=str(b),
                          args=[{"x": [gx, ends, [b]], "y": [gy, line(b), [r]]}, [1, 2, 4]]))
    fig.update_layout(showlegend=False, height=530, sliders=[dict(
        active=k0, steps=steps, pad=dict(t=80), font=dict(size=12),
        currentvalue=dict(prefix="slope = ", suffix=" extra rentals per °C", font=dict(size=18)))])
    fig.update_xaxes(title_text="temperature (°C)", row=1, col=1)
    fig.update_yaxes(title_text="rentals per day", range=[0, 9000], row=1, col=1)
    fig.update_xaxes(title_text="slope", row=1, col=2)
    fig.update_yaxes(range=[min(rss) * 0.9, max(rss) * 1.03], row=1, col=2)
    show(fig)


def fig_projection():
    """Least squares as a projection: data y, fit y-hat, residual e at a right angle."""
    fig = go.Figure()
    fig.add_shape(type="line", x0=-0.6, y0=0, x1=5.3, y1=0, line=dict(color=GREY, width=6))
    for x0, y0, x1, y1, c in [(0, 0, 1.6, 2.4, INK), (0, 0, 1.6, 0, BLUE), (1.6, 0, 1.6, 2.4, ORANGE)]:
        fig.add_annotation(x=x1, y=y1, ax=x0, ay=y0, xref="x", yref="y", axref="x", ayref="y",
                           text="", showarrow=True, arrowhead=2, arrowwidth=4, arrowcolor=c)
    fig.add_shape(type="path", path="M 1.6 0.22 L 1.82 0.22 L 1.82 0", line=dict(color=INK2, width=2))
    for x, y, text, color, anchor, size in [
            (1.45, 2.55, "<b>y</b> (data)", INK, "right", 20),
            (1.8, 1.2, "<b>e</b> (residual)", ORANGE, "left", 20),
            (1.6, -0.45, "<b>ŷ</b> (fit)", BLUE, "center", 20),
            (5.3, 0.2, "all possible predictions Xb", INK2, "right", 15)]:
        fig.add_annotation(x=x, y=y, text=text, showarrow=False, xanchor=anchor,
                           font=dict(size=size, color=color))
    fig.update_xaxes(visible=False, range=[-0.8, 5.5])
    fig.update_yaxes(visible=False, range=[-0.8, 2.9], scaleanchor="x")
    fig.update_layout(height=400,
                      title="<b>The fit is the closest point; the residual is at a right angle</b>")
    show(fig)


def _label(model, per_line=3):
    """'temp_c only', or '+ the other terms', three terms per line."""
    terms = [t.strip() for t in model.model.formula.split("~")[1].split("+")[1:]]
    if not terms:
        return "temp_c only"
    lines = [", ".join(terms[i:i + per_line]) for i in range(0, len(terms), per_line)]
    return "+ " + ",<br>".join(lines)


def fig_slopes(models, name="temp_c"):
    """Estimate and 95% CI of one coefficient across several models."""
    est = [m.params[name] for m in models]
    ci = [m.conf_int().loc[name] for m in models]
    fig = go.Figure(go.Scatter(
        x=est, y=[_label(m) for m in models], mode="markers+text",
        text=[f"<b>{e:.0f}</b>" for e in est], textposition="top center", textfont=dict(size=19),
        marker=dict(size=17, color=BLUE, line=dict(color="white", width=2)),
        error_x=dict(type="data", symmetric=False, array=[c[1] - e for c, e in zip(ci, est)],
                     arrayminus=[e - c[0] for c, e in zip(ci, est)], thickness=4, width=0, color=BLUE),
        hovertemplate="%{x:.0f} extra rentals per °C<extra></extra>"))
    fig.update_layout(title="<b>Same variable, three questions, three answers</b>", height=380,
                      xaxis_title="extra rentals per 1°C (estimate and 95% CI)")
    fig.update_yaxes(range=[len(models) - 0.5, -0.7], automargin=True)
    show(fig)


def fig_feels(df):
    """Temperature vs feels-like temperature."""
    r = df["temp_c"].corr(df["feels_c"])
    fig = go.Figure(go.Scatter(x=df["temp_c"], y=df["feels_c"], mode="markers",
                               marker=dict(color=AQUA, size=7, opacity=0.75),
                               hovertemplate="%{x} °C feels like %{y} °C<extra></extra>"))
    fig.update_layout(title=f"<b>Correlation {r:.3f}: almost the same variable</b>",
                      xaxis_title="temperature (°C)", yaxis_title="feels-like (°C)")
    show(fig)


def vif(model, name):
    """Variance inflation factor of one predictor in a fitted model."""
    return variance_inflation_factor(model.model.exog, model.model.exog_names.index(name))


def test_rmse(model, seed=590, train_share=0.75):
    """Refit the model on a random 75% of rows; return the prediction error (RMSE) on the rest."""
    df = model.model.data.frame
    idx = np.random.default_rng(seed).permutation(len(df))
    cut = int(train_share * len(df))
    train, test = df.iloc[idx[:cut]], df.iloc[idx[cut:]]
    fit = smf.ols(model.model.formula, data=train).fit()
    return float(np.sqrt(np.mean((test["rentals"] - fit.predict(test)) ** 2)))


def compare_models(without, with_, name="temp_c"):
    """Slope, std err, VIF and test error for two models, side by side."""
    rows = {label: {"slope": m.params[name], "std err": m.bse[name], "VIF": vif(m, name),
                    "test error (RMSE)": test_rmse(m)}
            for label, m in [("without feels_c", without), ("with feels_c", with_)]}
    out = pd.DataFrame(rows).T
    out.index.name = "model"
    return table(out, {"slope": "{:.0f}", "std err": "{:.1f}", "VIF": "{:.1f}",
                       "test error (RMSE)": "{:,.0f}"})


def fig_halves(without, with_, n=200, name="temp_c"):
    """Refit both models on n random halves of the rows; plot the two sets of slopes."""
    for label, m in [("without feels_c", without), ("with feels_c", with_)]:
        df = m.model.data.frame
        HALVES[label] = [smf.ols(m.model.formula, data=df.sample(frac=0.5, random_state=s))
                         .fit().params[name] for s in range(n)]
    fig = go.Figure()
    fig.add_histogram(x=HALVES["with feels_c"], name="with feels_c", marker_color=ORANGE,
                      opacity=0.8, xbins=dict(size=5))
    fig.add_histogram(x=HALVES["without feels_c"], name="without feels_c", marker_color=BLUE,
                      opacity=0.85, xbins=dict(size=5))
    fig.add_vline(x=0, line=dict(color=INK2, width=2))
    fig.update_layout(barmode="overlay", bargap=0.05, legend=dict(x=0.02, y=0.95),
                      title="<b>With feels-like in the model, the slope swings wildly</b>",
                      xaxis_title="temp_c slope (extra rentals per °C)", yaxis_title="refits")
    show(fig)

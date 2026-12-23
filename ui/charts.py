"""Altair charts styled to match the red theme (Altair ships with Streamlit)."""

import altair as alt
import pandas as pd

from ui import theme

_FONT = "Plus Jakarta Sans, Segoe UI, sans-serif"
OUTCOME_COLORS = alt.Scale(domain=["Diabetic", "Non-Diabetic"], range=[theme.PRIMARY, theme.SUCCESS])


def _style(chart: alt.Chart, height: int = 260) -> alt.Chart:
    return (chart.properties(height=height, background="transparent")
            .configure_view(stroke=None)
            .configure_axis(labelColor=theme.MUTED, titleColor=theme.MUTED, labelFont=_FONT, titleFont=_FONT,
                            gridColor="rgba(198,40,40,0.08)", domainColor="rgba(198,40,40,0.2)",
                            tickColor="rgba(198,40,40,0.2)", titleFontWeight=600, labelFontSize=11)
            .configure_legend(labelFont=_FONT, titleFont=_FONT, labelColor=theme.TEXT, orient="bottom"))


def histogram(df: pd.DataFrame, field: str, axis_title: str, color: str = theme.ACCENT) -> alt.Chart:
    chart = alt.Chart(df).mark_bar(color=color, cornerRadiusTopLeft=6, cornerRadiusTopRight=6,
                                   opacity=0.9).encode(
        x=alt.X(f"{field}:Q", bin=alt.Bin(maxbins=12), title=axis_title),
        y=alt.Y("count():Q", title="Count", axis=alt.Axis(tickMinStep=1, format="d")),
        tooltip=[alt.Tooltip(f"{field}:Q", bin=alt.Bin(maxbins=12), title=axis_title),
                 alt.Tooltip("count():Q", title="Count")],
    )
    return _style(chart)


def outcome_bars(diabetic: int, non_diabetic: int) -> alt.Chart:
    data = pd.DataFrame({"Outcome": ["Diabetic", "Non-Diabetic"], "Count": [diabetic, non_diabetic]})
    base = alt.Chart(data).encode(
        y=alt.Y("Outcome:N", title=None, sort=None, axis=alt.Axis(labelFontSize=12, labelFontWeight=600)),
        x=alt.X("Count:Q", title="Count", axis=alt.Axis(tickMinStep=1, format="d")),
    )
    bars = base.mark_bar(cornerRadiusTopRight=8, cornerRadiusBottomRight=8, height=34).encode(
        color=alt.Color("Outcome:N", scale=OUTCOME_COLORS, legend=None),
        tooltip=["Outcome", "Count"],
    )
    labels = base.mark_text(align="left", dx=6, font=_FONT, fontWeight=700, color=theme.TEXT).encode(text="Count:Q")
    return _style(bars + labels, height=170)

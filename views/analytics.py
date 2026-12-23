"""Analytics page: charts from real prediction records (or the dataset, if present)."""

import pandas as pd
import streamlit as st

from core import dataset, history
from ui import charts, theme
from ui.components import card_title, empty_state, glass, html, page_header

SOURCE_PREDICTIONS = "My predictions"
SOURCE_DATASET = "Training dataset"


def _charts(df: pd.DataFrame, outcome_col: str, outcome_title: str) -> None:
    diabetic = int((df[outcome_col] == 1).sum())
    non_diabetic = int((df[outcome_col] == 0).sum())

    left, right = st.columns(2, gap="medium")
    with left, glass("chart_glucose"):
        html(card_title("Glucose distribution", "droplet"))
        glucose = df[df["Glucose"].fillna(0) > 0]
        st.altair_chart(charts.histogram(glucose, "Glucose", "Glucose (mg/dL)", theme.ACCENT),
                        width="stretch")
    with right, glass("chart_bmi"):
        html(card_title("BMI distribution", "body"))
        bmi = df[df["BMI"].fillna(0) > 0]
        st.altair_chart(charts.histogram(bmi, "BMI", "BMI (kg/m²)", theme.PRIMARY), width="stretch")

    with glass("chart_outcome"):
        html(card_title(outcome_title, "chart"))
        st.altair_chart(charts.outcome_bars(diabetic, non_diabetic), width="stretch")


def render() -> None:
    page_header("Insights", "Analytics", "Charts built only from real records: your predictions in this session"
                + (", or the training dataset." if dataset.available() else "."))

    source = SOURCE_PREDICTIONS
    if dataset.available():
        source = st.segmented_control("Data source", [SOURCE_PREDICTIONS, SOURCE_DATASET],
                                      default=SOURCE_PREDICTIONS, label_visibility="collapsed") or SOURCE_PREDICTIONS

    if source == SOURCE_DATASET:
        df = dataset.load()
        html(f'<p class="muted" style="font-size:0.85rem">Pima Indians Diabetes dataset · {len(df)} records. '
             'Zero glucose and BMI values mean "not recorded" and are left out of those charts.</p>')
        _charts(df, "Outcome", "Diabetic vs non-diabetic (recorded outcome)")
        return

    df = history.as_frame()
    if df.empty:
        with glass("analytics_empty"):
            empty_state("No data to chart yet",
                        "Run a few predictions and their glucose, BMI and results will be charted here.", "chart")
        return
    html(f'<p class="muted" style="font-size:0.85rem">Based on {len(df)} prediction'
         f'{"s" if len(df) != 1 else ""} made in this session.</p>')
    _charts(df, "Result", "Diabetic vs non-diabetic predictions")

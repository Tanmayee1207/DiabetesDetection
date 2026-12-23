"""Dashboard page: welcome, prediction counts and recent predictions."""

import streamlit as st

from core import history
from ui.components import (card_title, empty_state, glass, html, result_pill,
                           stat_card)


def _fmt(value, digits: int = 0) -> str:
    if value is None:
        return "—"
    return f"{value:.{digits}f}"


def _recent_table(n: int = 5) -> None:
    df = history.as_frame().head(n)
    rows = "".join(
        f"<tr><td>{r['Time']}</td><td>{_fmt(r['Glucose'])}</td><td>{_fmt(r['BMI'], 1)}</td>"
        f"<td>{_fmt(r['Age'])}</td><td>{result_pill(r['Result'])}</td></tr>"
        for _, r in df.iterrows()
    )
    html('<div style="overflow-x:auto"><table class="tbl"><thead><tr><th>Time</th><th>Glucose</th><th>BMI</th>'
         f'<th>Age</th><th>Result</th></tr></thead><tbody>{rows}</tbody></table></div>')


def render() -> None:
    from navigation import PREDICTION  # imported here to avoid a circular import

    with glass("hero"):
        html('<div style="margin-bottom:0.6rem">'
             '<p class="eyebrow">Healthcare AI · Screening tool</p>'
             '<h1 class="page-title">Welcome to the Diabetes Detection System</h1>'
             '<p class="page-sub">Estimate diabetes risk from eight routine health measurements using a '
             'Support Vector Machine model trained on the Pima Indians Diabetes dataset. Results take seconds '
             'and stay private to this browser session.</p></div>')
        if st.button("Start a prediction", type="primary", icon=":material/arrow_forward:"):
            st.switch_page(PREDICTION)

    st.write("")
    c = history.counts()
    share = (lambda n: f"{n / c['total']:.0%} of predictions") if c["total"] else (lambda n: "No predictions yet")
    col1, col2, col3 = st.columns(3, gap="medium")
    with col1:
        stat_card("Total predictions", c["total"], "activity", "In this session")
    with col2:
        stat_card("Diabetic", c["diabetic"], "alert", share(c["diabetic"]), tone="deep")
    with col3:
        stat_card("Non-diabetic", c["non_diabetic"], "check", share(c["non_diabetic"]), tone="soft")

    st.write("")
    left, right = st.columns([1.5, 1], gap="medium")
    with left, glass("recent"):
        html(card_title("Recent predictions", "list"))
        if c["total"]:
            _recent_table()
            if st.button("Clear history", icon=":material/delete:"):
                history.clear()
                st.session_state.pop("last_prediction", None)
                st.rerun()
        else:
            empty_state("No predictions yet", "Your results will appear here after you run a prediction.")
    with right, glass("model"):
        html(card_title("Model at a glance", "cpu"))
        html('<dl class="kv">'
             '<dt>Algorithm</dt><dd>Support Vector Machine</dd>'
             '<dt>Kernel</dt><dd>RBF</dd>'
             '<dt>Training data</dt><dd>768 patient records</dd>'
             '<dt>Inputs</dt><dd>8 health measurements</dd>'
             '<dt>Test accuracy</dt><dd>89.0% (154 records)</dd>'
             '</dl>'
             '<p class="muted" style="font-size:0.8rem;margin:0.9rem 0 0">Accuracy as measured in the original '
             'training notebook. Real-world accuracy may be lower.</p>')

"""Prediction history kept in Streamlit session state (per browser session)."""

from datetime import datetime

import pandas as pd
import streamlit as st

from core.model import DIABETIC, FEATURES

_KEY = "prediction_history"


def _records() -> list:
    if _KEY not in st.session_state:
        st.session_state[_KEY] = []
    return st.session_state[_KEY]


def add(values: dict, result: int) -> dict:
    record = {"Time": datetime.now().strftime("%H:%M")}
    record.update({name: values.get(name) for name in FEATURES})
    record["Result"] = result
    _records().append(record)
    return record


def as_frame() -> pd.DataFrame:
    """All predictions, newest first."""
    columns = ["Time", *FEATURES, "Result"]
    return pd.DataFrame(list(reversed(_records())), columns=columns)


def counts() -> dict:
    records = _records()
    diabetic = sum(1 for r in records if r["Result"] == DIABETIC)
    return {"total": len(records), "diabetic": diabetic,
            "non_diabetic": len(records) - diabetic}


def clear() -> None:
    st.session_state[_KEY] = []

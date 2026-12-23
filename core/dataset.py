"""Optional access to the training dataset for the Analytics page.

The dataset is not part of this project. If you place the Kaggle file
`diabetes.csv` (Pima Indians Diabetes Database) in the project folder, the
Analytics page can chart it. Otherwise only real prediction records are used.
"""

from pathlib import Path

import pandas as pd
import streamlit as st

DATASET_PATH = Path(__file__).resolve().parent.parent / "diabetes.csv"


def available() -> bool:
    return DATASET_PATH.exists()


@st.cache_data
def load() -> pd.DataFrame:
    return pd.read_csv(DATASET_PATH)

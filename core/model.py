"""Loading the trained SVM model and turning user inputs into a prediction.

The preprocessing here is the corrected logic from the original app.py and is
intentionally unchanged: inputs are scaled with the exact mean and standard
deviation of the training data, and a 0 in the columns that were imputed
during training is treated as "missing".
"""

import pickle
from pathlib import Path

import numpy as np
import streamlit as st

MODEL_PATH = Path(__file__).resolve().parent.parent / "svm_model.pkl"

FEATURES = ['Pregnancies', 'Glucose', 'BloodPressure', 'SkinThickness',
            'Insulin', 'BMI', 'DiabetesPedigreeFunction', 'Age']

# Mean and standard deviation of each feature in the training data (the Pima
# Indians Diabetes dataset, after the notebook replaced zero Glucose,
# BloodPressure, SkinThickness, Insulin and BMI values with medians).
# The model was trained on data scaled with these exact values, so every
# input must be scaled the same way. They match the notebook's X.describe().
TRAIN_MEAN = np.array([3.845052, 121.677083, 72.389323, 29.089844,
                       141.753906, 32.434635, 0.471876, 33.240885])
TRAIN_STD = np.array([3.367384, 30.444321, 12.098155, 8.885030,
                      89.042819, 6.876017, 0.331113, 11.752573])

# In training, a 0 in these columns meant "missing". Treat a 0 input the
# same way by using the training average for that column.
ZERO_MEANS_MISSING = ['Glucose', 'BloodPressure', 'SkinThickness', 'Insulin', 'BMI']

DIABETIC = 1
NON_DIABETIC = 0


@st.cache_resource
def load_model():
    with open(MODEL_PATH, 'rb') as f:
        return pickle.load(f)


def preprocess(values: dict) -> np.ndarray:
    """Return a 1 x 8 array of scaled features, in the order of FEATURES.

    `values` maps each feature name to a number. A missing value (None) is
    treated as 0, which means "missing" for the ZERO_MEANS_MISSING columns.
    """
    row = np.array([float(values.get(name) or 0) for name in FEATURES])
    for col in ZERO_MEANS_MISSING:
        i = FEATURES.index(col)
        if row[i] == 0:
            row[i] = TRAIN_MEAN[i]
    return ((row - TRAIN_MEAN) / TRAIN_STD).reshape(1, -1)


def predict(values: dict) -> int:
    """Return DIABETIC (1) or NON_DIABETIC (0) for one set of inputs."""
    return int(load_model().predict(preprocess(values))[0])

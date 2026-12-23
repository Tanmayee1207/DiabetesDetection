"""Diabetes Prediction page: input form, validation and result card."""

import streamlit as st

from core import history
from core.model import DIABETIC, predict
from ui.components import (card_title, glass, html, icon,
                           page_header)

# field: (label, unit, help, min, max, step, format, required, valid_range)
# valid_range is the plausible range checked on submit. Optional fields may be
# left empty; the model then treats them as "not measured", as in training.
FIELDS = {
    "Pregnancies": ("Pregnancies", "count", "Number of times pregnant.", 0, 20, 1, None, True, (0, 20)),
    "Age": ("Age", "years", "Age in years. The model was trained on adults aged 21 and over.",
            1, 120, 1, None, True, (1, 120)),
    "DiabetesPedigreeFunction": ("Pedigree Function", "score",
                                 "Diabetes Pedigree Function: a score of diabetes history in relatives "
                                 "(typically 0.08 to 2.42).", 0.0, 3.0, 0.01, "%.3f", True, (0.05, 2.5)),
    "Glucose": ("Glucose", "mg/dL", "Plasma glucose 2 hours after an oral glucose tolerance test.",
                0.0, 300.0, 1.0, "%.0f", True, (40, 300)),
    "Insulin": ("Insulin", "μU/mL", "2-hour serum insulin. Leave empty if not measured.",
                0.0, 900.0, 1.0, "%.0f", False, (10, 900)),
    "BloodPressure": ("Blood Pressure", "mm Hg", "Diastolic blood pressure. Leave empty if not measured.",
                      0.0, 200.0, 1.0, "%.0f", False, (30, 150)),
    "BMI": ("BMI", "kg/m²", "Body mass index: weight in kg divided by height in metres squared.",
            0.0, 80.0, 0.1, "%.1f", True, (10, 70)),
    "SkinThickness": ("Skin Thickness", "mm", "Triceps skin-fold thickness. Leave empty if not measured.",
                      0.0, 100.0, 1.0, "%.0f", False, (5, 100)),
}

GROUPS = [
    ("profile", "Personal profile", "user", ["Pregnancies", "Age", "DiabetesPedigreeFunction"]),
    ("metabolic", "Blood & metabolic", "droplet", ["Glucose", "Insulin", "BloodPressure"]),
    ("body", "Body measurements", "body", ["BMI", "SkinThickness"]),
]


def _input(name: str):
    label, unit, help_text, lo, hi, step, fmt, required, _ = FIELDS[name]
    placeholder = f"{'Required' if required else 'Optional'} · {unit}"
    return st.number_input(label, min_value=lo, max_value=hi, value=None, step=step, format=fmt,
                           help=help_text, placeholder=placeholder, key=f"in_{name}")


def _validate(values: dict) -> list:
    errors = []
    for name, (label, _, _, _, _, _, _, required, (lo, hi)) in FIELDS.items():
        v = values.get(name)
        if v is None or (v == 0 and not required):
            if required:
                errors.append(f"{label} is required.")
            continue
        if not lo <= v <= hi:
            errors.append(f"{label} should be between {lo:g} and {hi:g}.")
    return errors


def _reference_notes(v: dict) -> list:
    """General clinical reference points. These are not used by the model."""
    notes = []
    g = v.get("Glucose") or 0
    if g >= 200:
        notes.append("Glucose is in the diabetic range for a 2-hour glucose test (200 mg/dL or more).")
    elif g >= 140:
        notes.append("Glucose is above the normal range for a 2-hour glucose test (140 mg/dL or more).")
    b = v.get("BMI") or 0
    if b >= 30:
        notes.append("BMI is in the obese range (30 or more), a major risk factor for type 2 diabetes.")
    elif b >= 25:
        notes.append("BMI is in the overweight range (25 to 29.9).")
    bp = v.get("BloodPressure") or 0
    if bp >= 90:
        notes.append("Diastolic blood pressure is high (90 mm Hg or more).")
    elif bp >= 80:
        notes.append("Diastolic blood pressure is elevated (80 to 89 mm Hg).")
    if (v.get("Age") or 0) >= 45:
        notes.append("Age 45 or over is a recognised risk factor for type 2 diabetes.")
    return notes


def _result_card(values: dict, result: int) -> None:
    if result == DIABETIC:
        html(f'<div class="result pos"><div class="r-head"><div class="r-ico">{icon("alert", 30)}</div>'
             '<div><p class="r-label">Prediction result</p><p class="r-value">Diabetic</p></div></div>'
             '<p class="r-text">The model classified these values as similar to people in the training data who '
             'had diabetes. This is a screening estimate, not a diagnosis. Please discuss it with a doctor, who can '
             'confirm with tests such as HbA1c or fasting glucose.</p></div>')
    else:
        html(f'<div class="glass result neg"><div class="r-head"><div class="r-ico">{icon("check", 30)}</div>'
             '<div><p class="r-label" style="color:var(--success)">Prediction result</p>'
             '<p class="r-value">Non-Diabetic</p></div></div>'
             '<p class="r-text">The model classified these values as similar to people in the training data who '
             'did not have diabetes. Keep up healthy habits and regular check-ups, especially if you have risk '
             'factors.</p></div>')


def _reference_card(values: dict) -> None:
    notes = _reference_notes(values)
    with glass("notes"):
        html(card_title("Reference checks", "list"))
        if notes:
            items = "".join(f'<li><span class="dot"></span><span>{n}</span></li>' for n in notes)
        else:
            items = ('<li><span class="dot ok"></span><span>Glucose, BMI, blood pressure and age are within '
                     'common reference ranges.</span></li>')
        html(f'<ul class="notes">{items}</ul>'
             '<p class="muted" style="font-size:0.8rem;margin:0.6rem 0 0">These general guidelines are shown for '
             'context only. They are not part of the model\'s calculation.</p>')


def render() -> None:
    page_header("Screening", "Diabetes Prediction",
                "Enter the eight health measurements below. Fields marked Optional can be left empty if not measured.")

    with st.form("prediction_form", border=False):
        values = {}
        for key, title, icon_name, names in GROUPS:
            with glass(f"group_{key}"):
                html(card_title(title, icon_name))
                for col, name in zip(st.columns(3, gap="medium"), names):
                    with col:
                        values[name] = _input(name)
        st.write("")
        _, mid, _ = st.columns([1, 1.2, 1])
        submitted = mid.form_submit_button("Run prediction", type="primary", width="stretch",
                                           icon=":material/monitor_heart:")

    if submitted:
        errors = _validate(values)
        if errors:
            st.session_state.pop("last_prediction", None)
            st.error("Please check these values:\n\n" + "\n".join(f"- {e}" for e in errors),
                     icon=":material/error:")
        else:
            result = predict(values)
            history.add(values, result)
            st.session_state["last_prediction"] = {"values": values, "result": result}
            if (values.get("Age") or 0) < 21:
                st.warning("The model was trained on adults aged 21 and over, so this result is less reliable.",
                           icon=":material/warning:")

    last = st.session_state.get("last_prediction")
    if last:
        st.write("")
        _result_card(last["values"], last["result"])
        st.write("")
        left, right = st.columns(2, gap="medium")
        with left:
            _reference_card(last["values"])
        with right, glass("result_disclaimer"):
            html(card_title("Health disclaimer", "shield"))
            html('<p class="muted" style="font-size:0.9rem;margin:0">This tool is a college project for learning '
                 'purposes. It uses a machine-learning model trained on a small public dataset and cannot diagnose '
                 'diabetes. Always consult a qualified healthcare professional for medical advice, diagnosis or '
                 'treatment.</p>')

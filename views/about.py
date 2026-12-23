"""About & Awareness page: diabetes basics, the dataset and the model."""

import streamlit as st

from ui.components import card_title, disclaimer, glass, html, page_header


def _list(items: list) -> str:
    return '<ul class="info-list">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def render() -> None:
    page_header("Learn", "About & Awareness",
                "Understand diabetes, how to lower your risk, and how this tool makes its predictions.")

    with glass("what"):
        html(card_title("What is diabetes?", "heart"))
        html('<p>Diabetes is a long-term condition in which blood sugar (glucose) stays too high, either because '
             'the body does not make enough insulin or cannot use it properly. <b>Type 1</b> diabetes is an '
             'autoimmune condition, usually diagnosed in children and young adults. <b>Type 2</b> diabetes is far '
             'more common and is strongly linked to weight, activity and family history. Over time, high blood '
             'sugar can damage the heart, kidneys, eyes and nerves, so early detection matters.</p>')

    st.write("")
    c1, c2 = st.columns(2, gap="medium")
    with c1, glass("symptoms"):
        html(card_title("Common symptoms", "activity"))
        html(_list(["Feeling very thirsty", "Urinating often, especially at night", "Feeling tired or weak",
                    "Unexplained weight loss", "Blurred vision", "Slow-healing cuts or frequent infections"]))
        html('<p class="muted" style="font-size:0.82rem;margin:0.6rem 0 0">Type 2 diabetes often has no '
             'symptoms at first, which is why screening is useful.</p>')
    with c2, glass("risks"):
        html(card_title("Risk factors", "alert"))
        html(_list(["Overweight or obesity (BMI 25 or more)", "Physical inactivity",
                    "Family history of diabetes", "Age 45 or over",
                    "High blood pressure", "History of gestational diabetes",
                    "Prediabetes (blood sugar above normal)"]))

    st.write("")
    with glass("prevention"):
        html(card_title("Prevention tips", "shield"))
        p1, p2 = st.columns(2, gap="large")
        with p1:
            html(_list(["Aim for at least 150 minutes of moderate activity each week",
                        "Lose 5–7% of body weight if overweight",
                        "Choose whole grains, vegetables and fibre-rich foods"]))
        with p2:
            html(_list(["Limit sugary drinks and highly processed foods",
                        "Avoid smoking and limit alcohol",
                        "Get blood sugar checked regularly if you have risk factors"]))

    st.write("")
    d1, d2 = st.columns(2, gap="medium")
    with d1, glass("dataset"):
        html(card_title("About the dataset", "database"))
        html('<p>The model was trained on the <b>Pima Indians Diabetes Database</b>, originally from the '
             'National Institute of Diabetes and Digestive and Kidney Diseases and published on Kaggle.</p>')
        html('<dl class="kv"><dt>Records</dt><dd>768 patients</dd>'
             '<dt>Population</dt><dd>Women of Pima heritage, aged 21+</dd>'
             '<dt>Outcomes</dt><dd>268 diabetic · 500 non-diabetic</dd>'
             '<dt>Features</dt><dd>8 health measurements</dd></dl>')
    with d2, glass("model_info"):
        html(card_title("About the model", "cpu"))
        html('<p>A <b>Support Vector Machine</b> (RBF kernel) chosen after comparing KNN, logistic regression, '
             'random forest and a neural network in the training notebook.</p>')
        html(_list(["Zero values for glucose, blood pressure, skin thickness, insulin and BMI were treated as "
                    "missing and filled with median values",
                    "All features were standardised before training; the app applies the same scaling to "
                    "your inputs",
                    "80/20 train–test split · 89.0% accuracy on the 154 test records"]))

    st.write("")
    disclaimer("Because the training data covers a small, specific population, predictions may be less accurate "
               "for other groups. This tool is for education only and is not a medical diagnosis.")

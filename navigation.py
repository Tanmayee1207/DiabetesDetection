"""The app's four pages, shared so pages can link to each other."""

import streamlit as st

from views import about, analytics, dashboard, prediction

DASHBOARD = st.Page(dashboard.render, title="Dashboard", icon=":material/space_dashboard:",
                    url_path="dashboard", default=True)
PREDICTION = st.Page(prediction.render, title="Diabetes Prediction", icon=":material/monitor_heart:",
                     url_path="prediction")
ANALYTICS = st.Page(analytics.render, title="Analytics", icon=":material/bar_chart:", url_path="analytics")
ABOUT = st.Page(about.render, title="About & Awareness", icon=":material/menu_book:", url_path="about")

PAGES = [DASHBOARD, PREDICTION, ANALYTICS, ABOUT]

"""Diabetes Detection System: Streamlit entry point.

Project layout:
  core/model.py    trained SVM loading, input scaling and prediction
  core/history.py  prediction history in session state
  core/dataset.py  optional diabetes.csv for the Analytics page
  ui/              theme (CSS), reusable components and charts
  views/           the four pages
  navigation.py    page registry used by the sidebar
"""

import streamlit as st

st.set_page_config(page_title="Diabetes Detection System", page_icon=":material/monitor_heart:",
                   layout="wide", initial_sidebar_state="auto")

from navigation import PAGES  # noqa: E402  (set_page_config must run first)
from ui import theme  # noqa: E402
from ui.components import html, icon  # noqa: E402

theme.apply()
current = st.navigation(PAGES, position="hidden")

with st.sidebar:
    html(f'<div class="brand"><div class="logo">{icon("activity", 22, 2.4)}</div>'
         '<div><p class="name">Diabetes Detection</p><p class="tag">AI screening system</p></div></div>')
    for page in PAGES:
        st.page_link(page)
    st.write("")
    html('<div class="side-note">For educational use only. This tool does not replace advice from a '
         'healthcare professional.</div>')

current.run()

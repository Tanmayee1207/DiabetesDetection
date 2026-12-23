"""Diabetes Detection System: Streamlit entry point.

Project layout:
  core/model.py    trained SVM loading, input scaling and prediction
  core/history.py  prediction history in session state
  core/dataset.py  optional diabetes.csv for the Analytics page
  ui/              theme (CSS), reusable components and charts
  views/           the four pages
  navigation.py    page registry used by the sidebar
  assets/logo.webp brand logo shown in the sidebar header
"""

import base64
from pathlib import Path

import streamlit as st

LOGO_PATH = Path(__file__).resolve().parent / "assets" / "logo.webp"


@st.cache_data
def logo_data_url() -> str:
    """The logo file's exact bytes as a data URL, so Streamlit shows it without re-encoding."""
    return "data:image/webp;base64," + base64.b64encode(LOGO_PATH.read_bytes()).decode()


st.set_page_config(page_title="Diabetes Detection System", page_icon=":material/monitor_heart:",
                   layout="wide", initial_sidebar_state="auto")

from navigation import PAGES  # noqa: E402  (set_page_config must run first)
from ui import theme  # noqa: E402
from ui.components import html  # noqa: E402

theme.apply()
current = st.navigation(PAGES, position="hidden")
st.logo(logo_data_url(), size="large")  # top-left of the sidebar; stays in the header when it is collapsed

with st.sidebar:
    for page in PAGES:
        st.page_link(page)
    st.write("")
    html('<div class="side-note">For educational use only. This tool does not replace advice from a '
         'healthcare professional.</div>')

current.run()

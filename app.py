import streamlit as st

st.set_page_config(
    page_title="Maternal Health Companion",
    page_icon="🌸",
    layout="centered",
)

from intake import show_intake_form
from summary import show_summary
from chat import show_chat

if "intake_done" not in st.session_state:
    st.session_state.intake_done = False

if "summary_shown" not in st.session_state:
    st.session_state.summary_shown = False

if "messages" not in st.session_state:
    st.session_state.messages = []

if not st.session_state.intake_done:
    show_intake_form()
else:
    show_summary()
    show_chat()

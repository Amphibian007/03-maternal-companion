import streamlit as st
from intake import show_intake_form
from summary import show_summary

if not st.session_state.get("intake_done", False):
    show_intake_form()
else:
    show_summary()

import random
import streamlit as st
from prompt_builder import build_system_prompt
from ollama_client import get_response

_ORDINAL_MAP = {1: "1st", 2: "2nd", 3: "3rd", 4: "4th or more"}

_QUOTES = [
    "You are growing a whole person. That is the most powerful thing a human being can do.",
    "Every moment of tiredness, every ache, every worry is proof of how deeply you already love.",
    "Your body knows exactly what it is doing. Trust it.",
    "There is no one in this world more ready for this than you.",
    "The love you feel right now, before you have even met each other, is real and it is enough.",
    "You are not alone in this. Every mother who came before you is with you today.",
    "Even on the hard days, something beautiful is growing.",
    "You are doing more than you know.",
    "Your baby already feels safe because of you.",
    "This is a sacred season of your life. You are carrying a miracle and doing it with grace.",
]


def _ordinal(n):
    return _ORDINAL_MAP.get(n, f"{n}th")


def show_summary():
    profile = st.session_state.user_profile

    if "summary_quote" not in st.session_state:
        st.session_state.summary_quote = random.choice(_QUOTES)

    st.markdown(f"*{st.session_state.summary_quote}*")
    st.write("")

    st.markdown(
        f"**Name:** {profile['name']} &nbsp;|&nbsp; "
        f"**Age:** {profile['age']} &nbsp;|&nbsp; "
        f"**Week:** {profile['weeks_pregnant']}  \n"
        f"**Pregnancy:** {_ordinal(profile['pregnancy_number'])} &nbsp;·&nbsp; "
        f"**Country:** {profile['country']}  \n"
        f"**Conditions:** {profile['conditions']} &nbsp;·&nbsp; "
        f"**Type:** {profile['pregnancy_type'].capitalize()}"
    )
    st.divider()

    with st.expander("Your Health Summary", expanded=False):
        if not st.session_state.get("summary_shown", False):
            system_prompt = build_system_prompt(profile)
            messages = [
                {
                    "role": "user",
                    "content": (
                        "Please give me a personalized health summary for my current "
                        "week of pregnancy. Cover nutrition, common symptoms I might "
                        "experience, and one thing I should watch out for."
                    ),
                }
            ]

            with st.spinner("Generating your health summary..."):
                stream = get_response(messages, system_prompt)

            if stream is None:
                st.error("Could not connect to Ollama. Make sure Ollama is running.")
            else:
                st.session_state.summary_text = st.write_stream(stream)
                st.session_state.summary_shown = True
        else:
            st.markdown(st.session_state.summary_text)

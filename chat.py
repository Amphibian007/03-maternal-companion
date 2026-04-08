import streamlit as st
from ollama_client import get_response
from prompt_builder import build_system_prompt


def show_chat():
    profile = st.session_state.user_profile

    if "system_prompt" not in st.session_state:
        st.session_state.system_prompt = build_system_prompt(profile)

    if "messages" not in st.session_state:
        st.session_state.messages = []

    if not st.session_state.messages:
        st.session_state.messages.append({
            "role": "assistant",
            "content": f"Hi {profile['name']}, feel free to ask me anything about your pregnancy.",
        })

    st.divider()
    st.markdown("### Ask me anything")

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    user_input = st.chat_input()

    if user_input:
        st.session_state.messages.append({"role": "user", "content": user_input})

        with st.chat_message("user"):
            st.markdown(user_input)

        stream = get_response(st.session_state.messages, st.session_state.system_prompt)

        if stream is None:
            st.error("Could not connect to Ollama. Make sure Ollama is running.")
        else:
            with st.chat_message("assistant"):
                response = st.write_stream(stream)
            st.session_state.messages.append({"role": "assistant", "content": response})

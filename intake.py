import streamlit as st

_PREGNANCY_MAP = {"1st": 1, "2nd": 2, "3rd": 3, "4th or more": 4}

_CONDITIONS_OPTIONS = [
    "Mild anemia",
    "Severe anemia",
    "Gestational diabetes",
    "Hypertension",
    "Thyroid condition",
    "Asthma",
]

_ERR = '<p style="color:#e74c3c; font-size:0.8rem; margin-top:30px">&#9888; {}</p>'


def show_intake_form():
    st.title("Maternal Health Companion!")
    st.subheader("Tell us about yourself")

    with st.form("intake_form"):
        name_col, name_err_col = st.columns([3, 2])
        with name_col:
            name = st.text_input("Name")
        name_err = name_err_col.empty()

        age_col, age_err_col = st.columns([3, 2])
        with age_col:
            age_input = st.text_input("Age", placeholder="20")
        age_err = age_err_col.empty()

        weeks_pregnant = st.number_input("Weeks pregnant", min_value=1, max_value=42, value=1, step=1)

        country_col, country_err_col = st.columns([3, 2])
        with country_col:
            country = st.text_input("Country")
        country_err = country_err_col.empty()

        pregnancy_selection = st.selectbox(
            "Which pregnancy is this?",
            options=["1st", "2nd", "3rd", "4th or more"],
        )
        selected_conditions = st.multiselect(
            "Conditions",
            options=_CONDITIONS_OPTIONS,
        )
        other_conditions = st.text_input("Other conditions (optional)")
        pregnancy_type = st.selectbox(
            "Single or twins?",
            options=["Single", "Twins"],
        )
        submitted = st.form_submit_button("Continue")

    if submitted:
        has_error = False

        if not name.strip():
            name_err.markdown(_ERR.format("Required"), unsafe_allow_html=True)
            has_error = True

        age = None
        if not age_input.strip():
            age_err.markdown(_ERR.format("Required"), unsafe_allow_html=True)
            has_error = True
        elif not age_input.strip().isdigit():
            age_err.markdown(_ERR.format("Numbers only"), unsafe_allow_html=True)
            has_error = True
        elif not (12 <= int(age_input.strip()) <= 60):
            age_err.markdown(_ERR.format("Must be 12 to 60"), unsafe_allow_html=True)
            has_error = True
        else:
            age = int(age_input.strip())

        if not country.strip():
            country_err.markdown(_ERR.format("Required"), unsafe_allow_html=True)
            has_error = True

        if not has_error:
            conditions_parts = list(selected_conditions)
            if other_conditions.strip():
                conditions_parts.append(other_conditions.strip())
            conditions_str = ", ".join(conditions_parts) if conditions_parts else "none"

            st.session_state.intake_done = True
            st.session_state.user_profile = {
                "name": name.strip(),
                "age": age,
                "weeks_pregnant": int(weeks_pregnant),
                "pregnancy_number": _PREGNANCY_MAP[pregnancy_selection],
                "country": country.strip(),
                "conditions": conditions_str,
                "pregnancy_type": pregnancy_type.lower(),
            }
            st.rerun()

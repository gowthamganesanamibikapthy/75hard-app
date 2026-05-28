import streamlit as st
import pandas as pd
from services.habits import load_user_habits, log_habit_completion, load_all_habits

def show_dashboard():
    st.header("Dashboard")
    user = st.session_state.get("user")
    if not user:
        st.info("Please login first from the Login page.")
        return

    st.subheader("Today")
    today = pd.Timestamp.now().date()
    habits = load_user_habits(user)

    if not habits:
        st.info("No habits found for your profile. Go to Habits page to load defaults.")
        return

    cols = st.columns(3)
    for i, h in enumerate(habits):
        with cols[i % 3]:
            checked = st.checkbox(f"{h['name']}", key=f"dash_{h['id']}")
            if checked:
                log_habit_completion(user, h["id"], today)
                st.success("Logged")

import streamlit as st
from services.habits import load_all_habits, assign_default_habits_to_user

def show_habits():
    st.header("Habits Library")
    user = st.session_state.get("user")
    all_habits = load_all_habits()

    st.subheader("21 Habit Framework")
    for h in all_habits:
        st.write(f"**{h['name']}** — {h['category']} — {h['type']}")

    st.markdown("---")
    if user:
        if st.button("Assign default 21 habits to my profile"):
            assign_default_habits_to_user(user)
            st.success("Assigned default habits to your profile")
    else:
        st.info("Login to assign habits to your profile")

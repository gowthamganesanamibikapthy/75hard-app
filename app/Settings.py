import streamlit as st

def show_settings():
    st.header("Settings")
    st.write("Profile and app settings will be managed here.")
    if st.button("Clear session"):
        st.session_state.user = None
        st.success("Session cleared")

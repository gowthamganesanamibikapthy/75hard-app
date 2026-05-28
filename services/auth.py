import streamlit as st
from services.supabase_client import get_supabase_client

def current_user():
    return st.session_state.get("user")

def require_login():
    if not current_user():
        st.warning("Please login first.")
        st.stop()

import streamlit as st
from services.supabase_client import get_supabase_client

def show_login():
    st.header("Login or Sign up")
    supabase = get_supabase_client()

    email = st.text_input("Email")
    password = st.text_input("Password", type="password")

    col1, col2 = st.columns(2)
    with col1:
        if st.button("Login"):
            if supabase:
                try:
                    user = supabase.auth.sign_in_with_password({"email": email, "password": password})
                    st.session_state.user = user
                    st.success("Logged in")
                except Exception as e:
                    st.error(f"Login failed: {e}")
            else:
                # local fallback
                st.session_state.user = {"email": email}
                st.success("Local mode: logged in")

    with col2:
        if st.button("Sign up"):
            if supabase:
                try:
                    supabase.auth.sign_up({"email": email, "password": password})
                    st.success("Sign up successful. Check your email.")
                except Exception as e:
                    st.error(f"Sign up failed: {e}")
            else:
                st.success("Local mode: pretend sign up successful")

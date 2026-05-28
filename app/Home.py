import streamlit as st

def show_home():
    st.title("🔥 75 Hard Challenge App")
    st.markdown(
        """
        Welcome. This is a minimal starter for the 75 Hard style challenge.
        Use the sidebar to navigate.  
        - Login to connect to Supabase.  
        - If Supabase keys are not set, the app runs in local fallback mode.
        """
    )

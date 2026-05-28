import streamlit as st

def get_profile(user):
    # Placeholder: in full app fetch profile from Supabase
    return {"email": user.get("email"), "gender": "unspecified", "age_group": "unspecified"}

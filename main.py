import streamlit as st
from app.Home import show_home
from app.Login import show_login
from app.Dashboard import show_dashboard
from app.Habits import show_habits
from app.Couples import show_couples
from app.Settings import show_settings

st.set_page_config(page_title="75 Hard App", page_icon="🔥", layout="wide")

PAGES = {
    "Home": show_home,
    "Login": show_login,
    "Dashboard": show_dashboard,
    "Habits": show_habits,
    "Couples": show_couples,
    "Settings": show_settings
}

st.sidebar.title("75 Hard App")
choice = st.sidebar.radio("Navigate", list(PAGES.keys()))

# Simple session user object
if "user" not in st.session_state:
    st.session_state.user = None

# Run selected page
page = PAGES[choice]
page()

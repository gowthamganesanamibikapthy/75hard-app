import streamlit as st
import json
from datetime import date
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parents[1] / "data"
HABITS_FILE = DATA_DIR / "habits.json"

def load_all_habits():
    with open(HABITS_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

def load_user_habits(user):
    # For MVP: return all 21 habits. Later filter by gender/age.
    return load_all_habits()

def assign_default_habits_to_user(user):
    # In full app: insert mapping into Supabase. For MVP we just acknowledge.
    st.write(f"Default 21 habits assigned to {user.get('email', 'local user')}")

def log_habit_completion(user, habit_id, entry_date):
    # Minimal local logging: store in session_state
    key = f"logs_{user.get('email','local')}"
    if key not in st.session_state:
        st.session_state[key] = []
    st.session_state[key].append({"habit_id": habit_id, "date": str(entry_date)})

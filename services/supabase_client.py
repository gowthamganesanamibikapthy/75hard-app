import streamlit as st
from supabase import create_client, Client
import os

def get_supabase_client() -> Client | None:
    url = st.secrets.get("SUPABASE_URL", "")
    key = st.secrets.get("SUPABASE_KEY", "")
    if url and key:
        try:
            client = create_client(url, key)
            return client
        except Exception as e:
            st.error(f"Supabase client error: {e}")
            return None
    else:
        # No keys provided: run in local fallback mode
        return None

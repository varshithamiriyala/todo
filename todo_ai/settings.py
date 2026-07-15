import streamlit as st
from database import db
from config import PRIORITIES, CATEGORIES
from notifications import notify_success

def render_settings():
    st.header("⚙️ Settings")
    st.subheader("Preferences")
    
    with st.form("settings_form"):
        default_priority = st.selectbox("Default Priority", PRIORITIES, index=1)
        default_category = st.selectbox("Default Category", CATEGORIES, index=0)
        
        submitted = st.form_submit_button("Save Settings")
        if submitted:
            with db.get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute("REPLACE INTO settings (key, value) VALUES ('default_priority', ?)", (default_priority,))
                cursor.execute("REPLACE INTO settings (key, value) VALUES ('default_category', ?)", (default_category,))
                conn.commit()
            notify_success("Settings saved successfully!")

def get_setting(key: str, default: str) -> str:
    rows = db.execute_query("SELECT value FROM settings WHERE key = ?", (key,))
    if rows:
        return rows[0]['value']
    return default

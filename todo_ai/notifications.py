import streamlit as st

def init_session_state():
    if 'tasks_updated' not in st.session_state:
        st.session_state.tasks_updated = False
    if 'current_page' not in st.session_state:
        st.session_state.current_page = "Dashboard"
        
def notify_success(message: str):
    st.toast(f"✅ {message}")
    
def notify_error(message: str):
    st.toast(f"🚨 {message}")
    st.error(message)

def notify_info(message: str):
    st.toast(f"ℹ️ {message}")

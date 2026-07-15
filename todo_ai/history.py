import streamlit as st
import pandas as pd
from database import db
from notifications import notify_success
import json

def render_history():
    st.header("🕒 Activity History")
    
    col1, col2 = st.columns([3, 1])
    with col2:
        if st.button("Clear History"):
            with db.get_connection() as conn:
                conn.cursor().execute("DELETE FROM history")
                conn.commit()
            notify_success("History cleared!")
            st.rerun()

    rows = db.execute_query("SELECT * FROM history ORDER BY timestamp DESC LIMIT 50")
    if not rows:
        st.info("No activity history found.")
        return

    df = pd.DataFrame([dict(r) for r in rows])
    for _, row in df.iterrows():
        with st.expander(f"{row['timestamp'][:19].replace('T', ' ')} - {row['action']} : {row['task_title']}"):
            st.write(f"**Task ID**: {row['task_id']}")
            c1, c2 = st.columns(2)
            with c1:
                st.write("**Previous**")
                st.json(json.loads(row['previous_values']))
            with c2:
                st.write("**Updated**")
                st.json(json.loads(row['updated_values']))

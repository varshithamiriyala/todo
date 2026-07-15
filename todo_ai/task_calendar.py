import streamlit as st
from datetime import datetime, date
from database import db
from utils import is_overdue

def render_calendar():
    st.header("📅 Calendar View")
    
    tasks = db.get_tasks()
    
    if not tasks:
        st.info("No tasks to display on calendar.")
        return
        
    tasks_by_date = {}
    for t in tasks:
        d = t['due_date']
        if d:
            if d not in tasks_by_date:
                tasks_by_date[d] = []
            tasks_by_date[d].append(t)
            
    dates_sorted = sorted(list(tasks_by_date.keys()))
    
    if not dates_sorted:
        st.info("No tasks have due dates assigned.")
        return
        
    for d in dates_sorted:
        st.subheader(f"Due: {d}")
        for t in tasks_by_date[d]:
            overdue = is_overdue(t['due_date']) and t['status'] != 'Completed'
            color = "🔴" if overdue else ("🟢" if t['status'] == "Completed" else "🟡")
            st.markdown(f"> {color} **{t['title']}** [{t['priority']}] - {t['status']}")

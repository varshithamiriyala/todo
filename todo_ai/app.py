import streamlit as st
import pandas as pd
from datetime import datetime

from logger import setup_logger
from database import db
from tasks import render_tasks
from history import render_history
from analytics import render_analytics
from settings import render_settings
from task_calendar import render_calendar
from export import export_to_csv, export_to_json, export_to_excel, export_to_pdf
from ai import ai_assistant
from utils import is_overdue, calculate_productivity_score

# Page config
st.set_page_config(page_title="AI To-Do List", page_icon="📋", layout="wide")

def render_dashboard():
    st.header("📋 Dashboard")
    
    tasks = db.get_tasks()
    total_tasks = len(tasks)
    pending_tasks = len([t for t in tasks if t['status'] != 'Completed'])
    completed_tasks = len([t for t in tasks if t['status'] == 'Completed'])
    overdue_count = len([t for t in tasks if is_overdue(t['due_date']) and t['status'] != 'Completed'])
    prod_score = calculate_productivity_score(tasks)
    
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Total Tasks", total_tasks)
    col2.metric("Pending", pending_tasks)
    col3.metric("Completed", completed_tasks)
    col4.metric("Overdue", overdue_count, "-1" if overdue_count > 0 else "0", delta_color="inverse")

    st.progress(prod_score / 100 if prod_score > 0 else 0.0, text=f"Productivity Score: {prod_score}%")
    
    st.markdown("---")
    st.markdown(ai_assistant.get_daily_summary(tasks))
    st.info(f"💡 AI Motivation: {ai_assistant.motivation_tip()}")

    st.subheader("Upcoming Deadlines")
    upcoming = [t for t in tasks if t['status'] != 'Completed' and t['due_date']]
    upcoming.sort(key=lambda x: x['due_date'])
    if upcoming:
        for u in upcoming[:5]:
            color = "🔴" if is_overdue(u['due_date']) else "🟢"
            st.write(f"- {color} **{u['title']}** due on {u['due_date']} ({u['priority']})")
    else:
        st.write("No upcoming deadlines!")

def render_export_import():
    st.header("📤 Export & Import")
    tasks = db.get_tasks(include_deleted=False)
    
    st.subheader("Export Data")
    if not tasks:
        st.warning("No tasks to export.")
    else:
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            csv_data = export_to_csv(tasks)
            st.download_button(label="Download CSV", data=csv_data, file_name="tasks_export.csv", mime="text/csv")
        with col2:
            json_data = export_to_json(tasks)
            st.download_button(label="Download JSON", data=json_data, file_name="tasks_export.json", mime="application/json")
        with col3:
            excel_data = export_to_excel(tasks)
            st.download_button(label="Download Excel", data=excel_data, file_name="tasks_export.xlsx", mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")
        with col4:
            try:
                pdf_data = export_to_pdf(tasks)
                st.download_button(label="Download PDF", data=pdf_data, file_name="tasks_export.pdf", mime="application/pdf")
            except Exception as e:
                st.error(f"Failed to generate PDF: {e}")

    st.subheader("Import Data")
    st.info("Feature under construction for importing.")

def main():
    st.sidebar.title("AI To-Do List")
    
    menu = ["Dashboard", "Tasks", "History", "Calendar", "Analytics", "Export / Import", "Settings", "About"]
    choice = st.sidebar.radio("Navigation", menu)
    
    if choice == "Dashboard":
        render_dashboard()
    elif choice == "Tasks":
        render_tasks()
    elif choice == "History":
        render_history()
    elif choice == "Calendar":
        render_calendar()
    elif choice == "Analytics":
        render_analytics()
    elif choice == "Export / Import":
        render_export_import()
    elif choice == "Settings":
        render_settings()
    elif choice == "About":
        st.header("ℹ️ About")
        st.write("Professional AI-powered To-Do List application built with Streamlit.")
        st.write("Provides task management with smart AI prioritization, deep analytics, and history tracking.")
        st.write("No authentication is required.")

if __name__ == "__main__":
    main()

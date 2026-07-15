import streamlit as st
import plotly.express as px
import pandas as pd
from database import db

def render_analytics():
    st.header("📊 Analytics & Insights")
    
    tasks = db.get_tasks()
    if not tasks:
        st.info("No tasks available to analyze.")
        return

    df = pd.DataFrame(tasks)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Tasks by Status")
        status_counts = df['status'].value_counts().reset_index()
        status_counts.columns = ['Status', 'Count']
        fig_status = px.pie(status_counts, names='Status', values='Count', hole=0.4, 
                            color_discrete_sequence=px.colors.sequential.RdBu)
        st.plotly_chart(fig_status, use_container_width=True)
        
    with col2:
        st.subheader("Tasks by Priority")
        priority_counts = df['priority'].value_counts().reset_index()
        priority_counts.columns = ['Priority', 'Count']
        fig_priority = px.bar(priority_counts, x='Priority', y='Count', color='Priority',
                              color_discrete_sequence=px.colors.qualitative.Pastel)
        st.plotly_chart(fig_priority, use_container_width=True)

    st.subheader("Tasks by Category")
    category_counts = df['category'].value_counts().reset_index()
    category_counts.columns = ['Category', 'Count']
    fig_cat = px.bar(category_counts, x='Category', y='Count', color='Category')
    st.plotly_chart(fig_cat, use_container_width=True)

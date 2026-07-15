import streamlit as st
import pandas as pd
from database import db
from config import CATEGORIES, PRIORITIES, STATUSES
from ai import ai_assistant
from notifications import notify_success, notify_info

def render_tasks():
    st.header("✅ Task Management")

    with st.expander("➕ Add New Task", expanded=False):
        with st.form("add_task_form"):
            title = st.text_input("Task Title *")
            desc = st.text_area("Description")
            
            c1, c2, c3 = st.columns(3)
            with c1:
                category = st.selectbox("Category", CATEGORIES)
            with c2:
                priority = st.selectbox("Priority", PRIORITIES)
            with c3:
                due_date = st.date_input("Due Date")
                
            use_ai = st.checkbox("✨ Use AI to optimize task (Auto-prioritize & categorize)")
                
            submitted = st.form_submit_button("Add Task")
            if submitted and title:
                final_cat = category
                final_pri = priority
                if use_ai:
                    final_cat = ai_assistant.auto_categorize(title, desc)
                    final_pri = ai_assistant.suggest_priority(title + " " + desc)
                    notify_info(f"AI assigned category '{final_cat}' and priority '{final_pri}'")
                    
                task_data = {
                    'title': title,
                    'description': desc,
                    'category': final_cat,
                    'priority': final_pri,
                    'due_date': str(due_date) if due_date else "",
                }
                db.add_task(task_data)
                notify_success("Task Added!")
                st.rerun()

    # Filters
    st.subheader("Filter & Search")
    f_col1, f_col2, f_col3, f_col4 = st.columns(4)
    search = f_col1.text_input("Search")
    f_status = f_col2.multiselect("Status", STATUSES, default=STATUSES)
    f_cat = f_col3.multiselect("Category", CATEGORIES, default=CATEGORIES)
    f_pri = f_col4.multiselect("Priority", PRIORITIES, default=PRIORITIES)
    
    tasks = db.get_tasks()
    
    # Apply filters
    if search:
        tasks = [t for t in tasks if search.lower() in t['title'].lower() or search.lower() in (t.get('description') or '').lower()]
    if f_status:
        tasks = [t for t in tasks if t['status'] in f_status]
    if f_cat:
        tasks = [t for t in tasks if t['category'] in f_cat]
    if f_pri:
        tasks = [t for t in tasks if t['priority'] in f_pri]

    if not tasks:
        st.info("No tasks found matching your criteria.")
        return

    for t in tasks:
        with st.container():
            col1, col2, col3, col4 = st.columns([0.5, 4, 2, 2])
            
            with col1:
                is_checked = t['status'] == 'Completed'
                if st.checkbox("Done", key=f"chk_{t['id']}", value=is_checked):
                    if not is_checked:
                        db.complete_task(t['id'], t['title'])
                        st.rerun()
                elif is_checked:
                    db.update_task(t['id'], {'status': 'Pending'}, t)
                    st.rerun()

            with col2:
                st.markdown(f"**{t['title']}**")
                if t['description']:
                    st.caption(t['description'][:50] + "..." if len(t['description']) > 50 else t['description'])

            with col3:
                st.write(f"📅 Due: {t['due_date'] if t['due_date'] else 'No Due Date'}")
                st.write(f"🏷️ {t['category']} | ⚡ {t['priority']}")

            with col4:
                c1, c2 = st.columns(2)
                with c1:
                    if st.button("🗑️", key=f"del_{t['id']}", help="Delete Task"):
                        db.delete_task(t['id'], t['title'])
                        st.rerun()
                with c2:
                    if st.button("✨", key=f"ai_{t['id']}", help="AI Suggestions"):
                        st.session_state[f'ai_suggest_{t["id"]}'] = True
                        
            if st.session_state.get(f'ai_suggest_{t["id"]}', False):
                st.info(f"AI Suggestion: {ai_assistant.generate_task_description(t['title'])}")
                subs = ai_assistant.break_into_subtasks(t['title'])
                st.write("Suggested Subtasks:")
                for sub in subs:
                    st.write(f"- {sub}")
                if st.button("Close AI Info", key=f"close_ai_{t['id']}"):
                    st.session_state[f'ai_suggest_{t["id"]}'] = False
                    st.rerun()
                    
            st.divider()

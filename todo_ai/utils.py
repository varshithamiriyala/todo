from datetime import datetime
import json
import streamlit as st

def calculate_productivity_score(tasks: list) -> int:
    if not tasks:
        return 0
    total = len(tasks)
    completed = len([t for t in tasks if t['status'] == 'Completed'])
    return int((completed / total) * 100)

def parse_date(date_str: str):
    if not date_str:
        return None
    try:
        from dateutil.parser import parse
        return parse(date_str)
    except:
        return None

def is_overdue(due_date_str: str) -> bool:
    if not due_date_str:
        return False
    date_obj = parse_date(due_date_str)
    if not date_obj:
        return False
    return date_obj.date() < datetime.now().date()

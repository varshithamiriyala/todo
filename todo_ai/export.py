import pandas as pd
import json
from fpdf import FPDF
from io import BytesIO

def export_to_csv(tasks_list) -> bytes:
    df = pd.DataFrame(tasks_list)
    return df.to_csv(index=False).encode('utf-8')

def export_to_json(tasks_list) -> bytes:
    return json.dumps(tasks_list, indent=4).encode('utf-8')

def export_to_excel(tasks_list) -> bytes:
    df = pd.DataFrame(tasks_list)
    output = BytesIO()
    with pd.ExcelWriter(output, engine='openpyxl') as writer:
        df.to_excel(writer, index=False, sheet_name='Tasks')
    return output.getvalue()

def export_to_pdf(tasks_list) -> bytes:
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", size=12)
    pdf.cell(200, 10, text="To-Do List Export", ln=True, align='C')
    for task in tasks_list:
        pdf.cell(200, 10, text=f"- [{task['status']}] {task['title']} (Due: {task['due_date']})", ln=True)
    return bytes(pdf.output(dest='S').encode('latin-1'))

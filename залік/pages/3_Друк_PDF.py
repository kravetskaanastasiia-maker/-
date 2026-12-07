import os
import streamlit as st
from web import load_tasks
from printer import print_tasks_to_pdf

st.set_page_config(page_title="Друк у PDF", page_icon="🖨️")

st.title("🖨️ Експорт завдань у PDF")
st.write("Сервіс формує PDF-документ із таблицею завдань, їх статусами та QR-кодом.")

tasks = load_tasks()
file_name = st.text_input("Назва PDF-файлу:", value="tasks_report.pdf")

if st.button("Сформувати PDF"):
    clean_name = file_name.strip() or "tasks_report.pdf"
    if not clean_name.endswith(".pdf"):
        clean_name += ".pdf"

    pdf_path = print_tasks_to_pdf(output_path=clean_name, tasks=tasks)
    st.success(f"PDF успішно збережено: `{pdf_path}`")

    with open(pdf_path, "rb") as pdf_file:
        st.download_button(
            label="⬇️ Завантажити PDF-файл",
            data=pdf_file,
            file_name=clean_name,
            mime="application/pdf"
        )
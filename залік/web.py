import streamlit as st
import json
import os

FILE_PATH = os.path.join("data", "tasks.json")


def load_tasks():
    if os.path.exists(FILE_PATH):
        try:
            with open(FILE_PATH, "r", encoding="utf-8") as f:
                return json.load(f)
        except (json.JSONDecodeError, IOError):
            return []
    return []


def save_tasks(tasks):
    os.makedirs("data", exist_ok=True)
    with open(FILE_PATH, "w", encoding="utf-8") as f:
        json.dump(tasks, f, ensure_ascii=False, indent=4)


st.set_page_config(page_title="TaskHub Web", page_icon="✅", layout="centered")

st.title("📋 TaskHub Web — Список завдань")
st.caption("Вебінтерфейс, синхронізований із базою data/tasks.json")

tasks = load_tasks()

filter_option = st.radio(
    "Фільтр завдань:",
    ["Усі", "Активні", "Виконані"],
    horizontal=True
)

if not tasks:
    st.info("Список завдань порожній. Перейдіть на вкладку **«Додати завдання»** у меню зліва.")
else:
    for i, task in enumerate(tasks):
        title_key = "text" if "text" in task else ("title" if "title" in task else list(task.keys())[0])
        done_key = "done" if "done" in task else ("completed" if "completed" in task else "status")

        is_done = bool(task.get(done_key, False))
        title_text = str(task.get(title_key, ""))

        if filter_option == "Активні" and is_done:
            continue
        if filter_option == "Виконані" and not is_done:
            continue

        col1, col2, col3 = st.columns([0.1, 0.72, 0.18])

        with col1:
            checked = st.checkbox("", value=is_done, key=f"check_{i}")
            if checked != is_done:
                tasks[i][done_key] = checked
                save_tasks(tasks)
                st.rerun()

        with col2:
            if is_done:
                st.markdown(f"~~{title_text}~~")
            else:
                st.markdown(f"**{title_text}**")

        with col3:
            if st.button("Видалити", key=f"del_{i}"):
                tasks.pop(i)
                save_tasks(tasks)
                st.rerun()

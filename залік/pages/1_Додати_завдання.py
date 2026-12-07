import streamlit as st
from web import load_tasks, save_tasks

st.set_page_config(page_title="Додати / Редагувати", page_icon="✏️")

st.title("✏️ Керування завданнями")

tasks = load_tasks()

if tasks:
    title_key = "text" if "text" in tasks[0] else ("title" if "title" in tasks[0] else list(tasks[0].keys())[0])
    done_key = "done" if "done" in tasks[0] else ("completed" if "completed" in tasks[0] else "status")
else:
    title_key = "text"
    done_key = "done"

st.subheader("Додати нове завдання")
with st.form("add_form", clear_on_submit=True):
    new_text = st.text_input("Назва завдання:", placeholder="Введіть текст завдання...")
    submitted = st.form_submit_button("Додати")

    if submitted:
        clean_text = new_text.strip()
        if not clean_text:
            st.warning("Помилка: поле не може бути порожнім!")
        else:
            tasks.append({title_key: clean_text, done_key: False})
            save_tasks(tasks)
            st.success(f"Завдання «{clean_text}» додано!")

st.divider()

st.subheader("Редагувати існуюче завдання")
if not tasks:
    st.info("Список порожній — нічого редагувати.")
else:
    options = [f"{i + 1}. {t.get(title_key, '')}" for i, t in enumerate(tasks)]
    selected_idx = st.selectbox(
        "Оберіть завдання:",
        range(len(tasks)),
        format_func=lambda idx: options[idx]
    )

    updated_text = st.text_input("Новий текст:", value=str(tasks[selected_idx].get(title_key, "")))
    if st.button("Зберегти зміни"):
        clean_updated = updated_text.strip()
        if not clean_updated:
            st.warning("Помилка: текст завдання не може бути порожнім!")
        else:
            tasks[selected_idx][title_key] = clean_updated
            save_tasks(tasks)
            st.success("Зміни збережено!")
            st.rerun()

import streamlit as st
from web import load_tasks, save_tasks

st.set_page_config(page_title="Статистика", page_icon="📊")

st.title("📊 Статистика завдань")

tasks = load_tasks()

if tasks:
    done_key = "done" if "done" in tasks[0] else ("completed" if "completed" in tasks[0] else "status")
else:
    done_key = "done"

total = len(tasks)
done_count = sum(1 for t in tasks if t.get(done_key, False))
active_count = total - done_count

col1, col2, col3 = st.columns(3)
col1.metric("Усього завдань", total)
col2.metric("Виконано", done_count)
col3.metric("Залишилось", active_count)

if total > 0:
    progress = done_count / total
    st.progress(progress, text=f"Виконано: {int(progress * 100)}%")

st.divider()

if done_count > 0:
    if st.button("Видалити всі виконані завдання"):
        tasks = [t for t in tasks if not t.get(done_key, False)]
        save_tasks(tasks)
        st.success("Виконані завдання очищено!")
        st.rerun()
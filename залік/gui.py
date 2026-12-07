import FreeSimpleGUI as sg
import json
import os
from printer import print_tasks_to_pdf

FILE_NAME = os.path.join("data", "tasks.json") if os.path.exists("data") else "tasks.json"


def load_tasks():
    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r", encoding="utf-8") as file:
                return json.load(file)
        except (json.JSONDecodeError, IOError):
            return []
    return []


def save_tasks(tasks):
    if os.path.dirname(FILE_NAME):
        os.makedirs(os.path.dirname(FILE_NAME), exist_ok=True)
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        json.dump(tasks, file, ensure_ascii=False, indent=4)


def format_tasks_for_list(tasks):
    formatted = []
    for i, task in enumerate(tasks, start=1):
        title_key = "text" if "text" in task else ("title" if "title" in task else list(task.keys())[0])
        done_key = "done" if "done" in task else ("completed" if "completed" in task else "status")
        status = "[✔]" if task.get(done_key, False) else "[  ]"
        formatted.append(f"{i}. {status} {task.get(title_key, '')}")
    return formatted


sg.theme("SystemDefault")
tasks = load_tasks()

layout = [
    [sg.Text("Введіть нове завдання:")],
    [
        sg.Input(key="-INPUT-", size=(42, 1)),
        sg.Button("Додати", key="-ADD-", bind_return_key=True)
    ],
    [sg.Text("Список завдань:")],
    [
        sg.Listbox(
            values=format_tasks_for_list(tasks),
            size=(55, 12),
            key="-LIST-",
            enable_events=True
        )
    ],
    [
        sg.Button("Виконано", key="-DONE-"),
        sg.Button("Редагувати", key="-EDIT-"),
        sg.Button("Видалити", key="-DELETE-"),
        sg.Button("Друк у PDF", key="-PRINT-"),
        sg.Push(),
        sg.Button("Вихід", key="-EXIT-")
    ]
]

window = sg.Window("TaskHub GUI — Менеджер завдань", layout)

while True:
    event, values = window.read()

    if event in (sg.WIN_CLOSED, "-EXIT-"):
        break

    elif event == "-ADD-":
        title = values["-INPUT-"].strip()
        if not title:
            sg.popup_warning("Помилка: поле завдання не може бути порожнім!", title="Увага")
            continue
        tasks.append({"text": title, "done": False})
        save_tasks(tasks)
        window["-LIST-"].update(format_tasks_for_list(tasks))
        window["-INPUT-"].update("")

    elif event == "-DONE-":
        if not values["-LIST-"]:
            sg.popup_warning("Спочатку виберіть завдання зі списку!", title="Увага")
            continue
        index = window["-LIST-"].get_indexes()[0]
        done_key = "done" if "done" in tasks[index] else ("completed" if "completed" in tasks[index] else "status")
        tasks[index][done_key] = not tasks[index].get(done_key, False)
        save_tasks(tasks)
        window["-LIST-"].update(format_tasks_for_list(tasks))

    elif event == "-EDIT-":
        if not values["-LIST-"]:
            sg.popup_warning("Виберіть завдання для редагування!", title="Увага")
            continue
        index = window["-LIST-"].get_indexes()[0]
        title_key = "text" if "text" in tasks[index] else ("title" if "title" in tasks[index] else list(tasks[index].keys())[0])
        new_title = sg.popup_get_text("Змініть текст завдання:", default_text=tasks[index].get(title_key, ""), title="Редагування")
        if new_title is not None:
            new_title = new_title.strip()
            if not new_title:
                sg.popup_warning("Текст завдання не може бути порожнім!", title="Увага")
            else:
                tasks[index][title_key] = new_title
                save_tasks(tasks)
                window["-LIST-"].update(format_tasks_for_list(tasks))

    elif event == "-DELETE-":
        if not values["-LIST-"]:
            sg.popup_warning("Виберіть завдання, яке хочете видалити!", title="Увага")
            continue
        index = window["-LIST-"].get_indexes()[0]
        confirm = sg.popup_yes_no("Видалити вибране завдання?", title="Підтвердження")
        if confirm == "Yes":
            tasks.pop(index)
            save_tasks(tasks)
            window["-LIST-"].update(format_tasks_for_list(tasks))

    elif event == "-PRINT-":
        pdf_path = print_tasks_to_pdf(tasks=tasks)
        sg.popup(f"PDF-звіт успішно створено!
Файл збережено тут:
{pdf_path}", title="Друк у PDF")

window.close()

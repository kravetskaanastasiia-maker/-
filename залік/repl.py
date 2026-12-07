import functions
from printer import print_tasks_to_pdf


def show_help():
    print("""
Доступні команди TaskHub REPL:
  list                - показати список завдань
  add <текст>         - додати нове завдання
  edit <id> <текст>   - змінити текст завдання
  done <id>           - позначити завдання як виконане
  delete <id>         - видалити завдання
  print [файл.pdf]    - сформувати PDF-файл зі списком завдань
  help                - показати довідку
  exit                - вийти з програми
""")


def main():
    print("Вітаємо у TaskHub REPL! Введіть 'help' для перегляду команд.")
    while True:
        try:
            raw = input("taskhub> ").strip()
        except (EOFError, KeyboardInterrupt):
            print("
Вихід...")
            break

        if not raw:
            continue

        parts = raw.split(maxsplit=1)
        command = parts[0].lower()
        arg = parts[1].strip() if len(parts) > 1 else ""

        try:
            if command in ("exit", "quit"):
                print("До побачення!")
                break

            elif command == "help":
                show_help()

            elif command == "list":
                tasks = functions.load_tasks()
                if not tasks:
                    print("Список завдань порожній.")
                else:
                    for idx, task in enumerate(tasks, start=1):
                        title = task.get("text", task.get("title", ""))
                        status = "✔" if task.get("done", False) else " "
                        print(f"{idx}. [{status}] {title}")

            elif command == "add":
                if not arg:
                    print("Використання: add <текст завдання>")
                    continue
                functions.add_task(arg)
                print(f"Завдання «{arg}» додано!")

            elif command == "edit":
                sub = arg.split(maxsplit=1)
                if len(sub) < 2 or not sub[0].isdigit():
                    print("Використання: edit <номер> <новий текст>")
                    continue
                functions.edit_task(int(sub[0]), sub[1])
                print(f"Завдання №{sub[0]} оновлено!")

            elif command == "done":
                if not arg.isdigit():
                    print("Використання: done <номер>")
                    continue
                functions.mark_done(int(arg))
                print(f"Завдання №{arg} виконано!")

            elif command == "delete":
                if not arg.isdigit():
                    print("Використання: delete <номер>")
                    continue
                functions.delete_task(int(arg))
                print(f"Завдання №{arg} видалено!")

            elif command == "print":
                out_file = arg if arg else "tasks_report.pdf"
                path = print_tasks_to_pdf(output_path=out_file)
                print(f"PDF-звіт успішно збережено: {path}")

            else:
                print(f"Невідома команда: '{command}'. Введіть 'help' для списку команд.")

        except (ValueError, IndexError) as e:
            print(f"Помилка: {e}")


if __name__ == "__main__":
    main()

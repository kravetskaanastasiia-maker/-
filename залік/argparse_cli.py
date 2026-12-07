import argparse
import functions
from printer import print_tasks_to_pdf


def main():
    parser = argparse.ArgumentParser(description="TaskHub CLI (Argparse) — керування списком завдань")
    subparsers = parser.add_subparsers(dest="command", required=True)

    # list
    subparsers.add_parser("list", help="Показати всі завдання")

    # add
    add_parser = subparsers.add_parser("add", help="Додати нове завдання")
    add_parser.add_argument("text", help="Текст завдання")

    # edit
    edit_parser = subparsers.add_parser("edit", help="Редагувати завдання")
    edit_parser.add_argument("id", type=int, help="Номер завдання")
    edit_parser.add_argument("text", help="Новий текст завдання")

    # done
    done_parser = subparsers.add_parser("done", help="Позначити завдання як виконане")
    done_parser.add_argument("id", type=int, help="Номер завдання")

    # delete
    delete_parser = subparsers.add_parser("delete", help="Видалити завдання")
    delete_parser.add_argument("id", type=int, help="Номер завдання")

    # print
    print_parser = subparsers.add_parser("print", help="Сформувати PDF-файл зі списком завдань")
    print_parser.add_argument("-o", "--output", default="tasks_report.pdf", help="Назва PDF-файлу")

    args = parser.parse_args()

    try:
        if args.command == "list":
            tasks = functions.load_tasks()
            if not tasks:
                print("Список завдань порожній.")
            else:
                for idx, task in enumerate(tasks, start=1):
                    title = task.get("text", task.get("title", ""))
                    status = "✔" if task.get("done", False) else " "
                    print(f"{idx}. [{status}] {title}")

        elif args.command == "add":
            functions.add_task(args.text)
            print(f"Завдання «{args.text}» додано!")

        elif args.command == "edit":
            functions.edit_task(args.id, args.text)
            print(f"Завдання №{args.id} оновлено!")

        elif args.command == "done":
            functions.mark_done(args.id)
            print(f"Завдання №{args.id} виконано!")

        elif args.command == "delete":
            functions.delete_task(args.id)
            print(f"Завдання №{args.id} видалено!")

        elif args.command == "print":
            path = print_tasks_to_pdf(output_path=args.output)
            print(f"PDF-звіт успішно збережено: {path}")

    except (ValueError, IndexError) as e:
        print(f"Помилка: {e}")


if __name__ == "__main__":
    main()

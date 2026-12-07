import typer
import functions
from printer import print_tasks_to_pdf

app = typer.Typer(help="TaskHub CLI (Typer) — керування списком завдань")


@app.command(name="list")
def list_tasks():
    """Показати всі завдання."""
    tasks = functions.load_tasks()
    if not tasks:
        typer.secho("Список завдань порожній.", fg=typer.colors.YELLOW)
        return
    for idx, task in enumerate(tasks, start=1):
        title = task.get("text", task.get("title", ""))
        status = "✔" if task.get("done", False) else " "
        typer.echo(f"{idx}. [{status}] {title}")


@app.command()
def add(text: str):
    """Додати нове завдання."""
    try:
        functions.add_task(text)
        typer.secho(f"Завдання «{text}» додано!", fg=typer.colors.GREEN)
    except ValueError as e:
        typer.secho(f"Помилка: {e}", fg=typer.colors.RED)


@app.command()
def edit(task_id: int, new_text: str):
    """Редагувати завдання за номером."""
    try:
        functions.edit_task(task_id, new_text)
        typer.secho(f"Завдання №{task_id} оновлено!", fg=typer.colors.GREEN)
    except (IndexError, ValueError) as e:
        typer.secho(f"Помилка: {e}", fg=typer.colors.RED)


@app.command()
def done(task_id: int):
    """Позначити завдання як виконане."""
    try:
        functions.mark_done(task_id)
        typer.secho(f"Завдання №{task_id} виконано!", fg=typer.colors.GREEN)
    except IndexError as e:
        typer.secho(f"Помилка: {e}", fg=typer.colors.RED)


@app.command()
def delete(task_id: int):
    """Видалити завдання."""
    try:
        functions.delete_task(task_id)
        typer.secho(f"Завдання №{task_id} видалено!", fg=typer.colors.GREEN)
    except IndexError as e:
        typer.secho(f"Помилка: {e}", fg=typer.colors.RED)


@app.command(name="print")
def print_pdf(output: str = typer.Option("tasks_report.pdf", "--output", "-o", help="Назва PDF-файлу")):
    """Сформувати PDF-файл зі списком завдань та QR-кодом."""
    path = print_tasks_to_pdf(output_path=output)
    typer.secho(f"PDF-звіт успішно збережено: {path}", fg=typer.colors.GREEN)


if __name__ == "__main__":
    app()

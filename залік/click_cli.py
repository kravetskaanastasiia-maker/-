import click
import functions
from printer import print_tasks_to_pdf


@click.group()
def cli():
    """TaskHub CLI (Click) — керування списком завдань."""
    pass


@cli.command(name="list")
def list_tasks():
    """Показати всі завдання."""
    tasks = functions.load_tasks()
    if not tasks:
        click.echo("Список завдань порожній.")
        return
    for idx, task in enumerate(tasks, start=1):
        title = task.get("text", task.get("title", ""))
        status = "✔" if task.get("done", False) else " "
        click.echo(f"{idx}. [{status}] {title}")


@cli.command()
@click.argument("text")
def add(text):
    """Додати нове завдання."""
    try:
        functions.add_task(text)
        click.echo(f"Завдання «{text}» додано!")
    except ValueError as e:
        click.echo(f"Помилка: {e}")


@cli.command()
@click.argument("task_id", type=int)
@click.argument("new_text")
def edit(task_id, new_text):
    """Редагувати завдання."""
    try:
        functions.edit_task(task_id, new_text)
        click.echo(f"Завдання №{task_id} оновлено!")
    except (IndexError, ValueError) as e:
        click.echo(f"Помилка: {e}")


@cli.command()
@click.argument("task_id", type=int)
def done(task_id):
    """Позначити завдання як виконане."""
    try:
        functions.mark_done(task_id)
        click.echo(f"Завдання №{task_id} виконано!")
    except IndexError as e:
        click.echo(f"Помилка: {e}")


@cli.command()
@click.argument("task_id", type=int)
def delete(task_id):
    """Видалити завдання."""
    try:
        functions.delete_task(task_id)
        click.echo(f"Завдання №{task_id} видалено!")
    except IndexError as e:
        click.echo(f"Помилка: {e}")


@cli.command(name="print")
@click.option("--output", "-o", default="tasks_report.pdf", help="Назва PDF-файлу")
def print_pdf(output):
    """Сформувати PDF-файл зі списком завдань та QR-кодом."""
    path = print_tasks_to_pdf(output_path=output)
    click.echo(f"PDF-звіт успішно збережено: {path}")


if __name__ == "__main__":
    cli()

import os
import json
import pandas as pd
import qrcode
from fpdf import FPDF

DATA_FILE = os.path.join("data", "tasks.json") if os.path.exists("data") else "tasks.json"
DEFAULT_PDF = "tasks_report.pdf"
QR_TEMP = "temp_qr.png"


def _load_tasks():
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except (json.JSONDecodeError, IOError):
            return []
    return []


class TaskPrinter:
    def __init__(self, output_path: str = DEFAULT_PDF):
        self.output_path = output_path

    def generate_pdf(self, tasks: list | None = None) -> str:
        if tasks is None:
            tasks = _load_tasks()

        # 1. Обробка даних через pandas
        rows = []
        for idx, task in enumerate(tasks, start=1):
            title_key = "title" if "title" in task else ("text" if "text" in task else list(task.keys())[0])
            done_key = "done" if "done" in task else ("completed" if "completed" in task else "status")
            is_done = bool(task.get(done_key, False))
            rows.append({
                "№": idx,
                "Завдання": str(task.get(title_key, "")),
                "Статус": "Виконано" if is_done else "Активне"
            })

        df = pd.DataFrame(rows, columns=["№", "Завдання", "Статус"])

        # 2. Генерація QR-коду (з короткою статистикою по списку)
        total = len(df)
        done_count = int((df["Статус"] == "Виконано").sum()) if total > 0 else 0
        qr_payload = f"TaskHub Report | Total: {total} | Done: {done_count}"

        qr = qrcode.QRCode(version=1, box_size=6, border=2)
        qr.add_data(qr_payload)
        qr.make(fit=True)
        img = qr.make_image(fill_color="black", back_color="white")
        img.save(QR_TEMP)

        # 3. Оформлення сторінки PDF через FPDF
        pdf = FPDF()
        pdf.add_page()

        # Підключення шрифту з підтримкою кирилиці (Windows Arial)
        font_path = r"C:\Windows\Fonts\arial.ttf"
        if os.path.exists(font_path):
            pdf.add_font("ArialCyr", "", font_path)
            pdf.add_font("ArialCyr", "B", r"C:\Windows\Fonts\arialbd.ttf" if os.path.exists(r"C:\Windows\Fonts\arialbd.ttf") else font_path)
            font_name = "ArialCyr"
        else:
            font_name = "Helvetica"

        # Заголовок документа
        pdf.set_font(font_name, "B", 16)
        pdf.cell(0, 12, "TaskHub — Звіт зі списку завдань", new_x="LMARGIN", new_y="NEXT", align="C")
        pdf.ln(4)

        # Шапка таблиці
        pdf.set_font(font_name, "B", 11)
        pdf.set_fill_color(230, 230, 230)
        pdf.cell(15, 10, "№", border=1, align="C", fill=True)
        pdf.cell(135, 10, "Завдання", border=1, align="L", fill=True)
        pdf.cell(40, 10, "Статус", border=1, align="C", fill=True, new_x="LMARGIN", new_y="NEXT")

        # Рядки таблиці з DataFrame
        pdf.set_font(font_name, "", 11)
        if df.empty:
            pdf.cell(190, 10, "Список завдань порожній", border=1, align="C", new_x="LMARGIN", new_y="NEXT")
        else:
            for _, row in df.iterrows():
                pdf.cell(15, 10, str(row["№"]), border=1, align="C")
                pdf.cell(135, 10, str(row["Завдання"])[:65], border=1, align="L")
                pdf.cell(40, 10, str(row["Статус"]), border=1, align="C", new_x="LMARGIN", new_y="NEXT")

        pdf.ln(10)

        # Додавання QR-коду внизу сторінки
        pdf.set_font(font_name, "", 10)
        pdf.cell(0, 8, "QR-код зведення (відскануйте для перевірки статусу):", new_x="LMARGIN", new_y="NEXT")
        pdf.image(QR_TEMP, w=35)

        pdf.output(self.output_path)

        # Видаляємо тимчасовий файл картинки QR
        if os.path.exists(QR_TEMP):
            os.remove(QR_TEMP)

        return os.path.abspath(self.output_path)


def print_tasks_to_pdf(output_path: str = DEFAULT_PDF, tasks: list | None = None) -> str:
    return TaskPrinter(output_path).generate_pdf(tasks)
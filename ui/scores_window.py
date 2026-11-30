import tkinter as tk
import mysql.connector
from database import DB_USER
from tkinter import messagebox, simpledialog, ttk
from reprositories.scores import fetch_scores
from ui.tables_window import open_tables_window

def run(): #створює вікно
    def load_scores(): #спрацьовує при натисканні кнопки
        password = simpledialog.askstring("Підключення до MySQL", f"Введіть пароль користувача {DB_USER}:", show="*",
                                          parent=window, )
        if password is None:
            return

        try:
            rows = fetch_scores(password)

        except mysql.connector.Error as error:
            messagebox.showerror("Помилка MySQL", str(error), parent=window)
            return

        for item in table.get_children():
            table.delete(item)

        for row in rows:
            table.insert("", "end", values=row)

        status.set(f"Кількість оцінок: {len(rows)}")


    window = tk.Tk()
    window.title("Оцінювання якості ШІ-моделей")
    window.geometry("960x480")

    frame = ttk.Frame(window, padding=12)
    frame.pack(fill="both", expand=True)

    button = ttk.Button(frame, text="Завантажити оцінки", command=load_scores)
    button.pack(anchor="w", pady=(0, 10))

    ttk.Button(frame, text="Переглянути таблиці", command=lambda: open_tables_window(window),).pack(anchor="w", pady=(0, 10))

    columns = ("result_id", "actual_output", "metric_name", "score_value")
    table = ttk.Treeview(frame, columns=columns, show="headings")

    table.heading("result_id", text="Код результату")
    table.heading("actual_output", text="Відповідь моделі")
    table.heading("metric_name", text="Метрика")
    table.heading("score_value", text="Оцінка")

    table.column("result_id", width=110, anchor="center", stretch=False)
    table.column("actual_output", width=500)
    table.column("metric_name", width=170)
    table.column("score_value", width=90, anchor="center", stretch=False)

    status = tk.StringVar(value="Натисніть «Завантажити оцінки»")
    ttk.Label(frame, textvariable=status).pack(side="bottom", anchor="w", pady=(8, 0))

    scrollbar = ttk.Scrollbar(frame, orient="vertical", command=table.yview)
    scrollbar.pack(side="right", fill="y")
    table.configure(yscrollcommand=scrollbar.set)
    table.pack(fill="both", expand=True)
    window.mainloop()

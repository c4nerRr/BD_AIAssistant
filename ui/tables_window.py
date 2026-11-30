import tkinter as tk
from functools import partial
from tkinter import messagebox, simpledialog, ttk

import mysql.connector

from database import DB_USER
from reprositories.tables import TABLE_CATALOG, fetch_table


def open_tables_window(parent):
    password = simpledialog.askstring(
        "Підключення до MySQL",
        f"Введіть пароль користувача {DB_USER}:",
        show="*",
        parent=parent,
    )
    if password is None:
        return

    window = tk.Toplevel(parent)
    window.title("Таблиці бази даних")
    window.geometry("1100x550")

    #це ліво тут кнопочкі таблиц
    sidebar = ttk.Frame(window, padding=10)
    sidebar.pack(side="left", fill="y")

    #це тут право — назва, опис і дані вибраної таблиці
    content = ttk.Frame(window, padding=10)
    content.pack(side="left", fill="both", expand=True)
    content.columnconfigure(0, weight=1)
    content.rowconfigure(2, weight=1)

    title = ttk.Label(content, text="Оберіть таблицю")
    title.grid(row=0, column=0, sticky="w")

    description = ttk.Label(content, wraplength=700, justify="left")
    description.grid(row=1, column=0, sticky="w", pady=(4, 10))

    table = ttk.Treeview(content, show="headings")
    table.grid(row=2, column=0, sticky="nsew")

    scroll_y = ttk.Scrollbar(content, orient="vertical", command=table.yview)
    scroll_y.grid(row=2, column=1, sticky="ns")

    scroll_x = ttk.Scrollbar(content, orient="horizontal", command=table.xview)
    scroll_x.grid(row=3, column=0, sticky="ew")

    table.configure(yscrollcommand=scroll_y.set, xscrollcommand=scroll_x.set)

    def show_table(table_name):
        try:
            columns, rows = fetch_table(password, table_name)
        except mysql.connector.Error as error:
            messagebox.showerror("Помилка MySQL", str(error), parent=window)
            return

        info = TABLE_CATALOG[table_name]
        title.configure(text=info["title"])
        description.configure(text=info["description"])

        for item in table.get_children():
            table.delete(item)

        table.configure(columns=columns)
        for column in columns:
            table.heading(column, text=column)
            table.column(column, width=160, stretch=False)

        for row in rows:
            table.insert("", "end", values=row)

    for table_name, info in TABLE_CATALOG.items():
        ttk.Button(
            sidebar,
            text=info["title"],
            command=partial(show_table, table_name),
        ).pack(fill="x", pady=2)
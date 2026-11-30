import json
from pathlib import Path

from database import connect


catalog_path = Path(__file__).resolve().parent.parent / "table_catalog.json"

with catalog_path.open(encoding="utf-8") as file:
    TABLE_CATALOG = json.load(file)


def fetch_table(password, table_name):
    if table_name not in TABLE_CATALOG:
        raise ValueError(f"Невідома таблиця: {table_name}")

    with connect(password) as connection:
        with connection.cursor() as cursor:
            cursor.execute(f"SELECT * FROM `{table_name}`")
            columns = cursor.column_names
            rows = cursor.fetchall()

    return columns, rows
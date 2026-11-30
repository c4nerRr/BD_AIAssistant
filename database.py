import mysql.connector

DB_USER = "c4ner"


def connect(password):
    return mysql.connector.connect(
        host="127.0.0.1",
        port=3306,
        user=DB_USER,
        password=password,
        database="assistantsai",
        connection_timeout=5,
    )
import os

import psycopg


def get_connection() -> psycopg.Connection:
    return psycopg.connect(
        host="localhost",
        dbname=os.environ.get("PG_DBNAME", "autoservice"),
        user="postgres",
        password=os.environ["PG_PASSWORD"],
    )


def init_db() -> None:
    with get_connection() as conn:
        cur = conn.cursor()
        cur.execute(""" CREATE TABLE IF NOT EXISTS services (
        id SERIAL PRIMARY KEY,  name TEXT NOT NULL, description TEXT, price_from INTEGER NOT NULL)""")


def get_services() -> list[dict]:
    with get_connection() as conn:
        cur = conn.cursor()
        cur.execute("SELECT * FROM services")
        services = cur.fetchall()
        list_services = []
        for id, name, description, price in services:
            list_services.append(
                {"id": id, "name": name, "description": description, "price": price}
            )
        return list_services

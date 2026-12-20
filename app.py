"""
Exemplo propositalmente vulnerável para laboratório de AppSec.
NÃO use este código em produção.
"""

import sqlite3


def init_db(conn: sqlite3.Connection) -> None:
    cursor = conn.cursor()
    cursor.execute(
        "CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, username TEXT, password TEXT)"
    )
    cursor.execute(
        "INSERT OR IGNORE INTO users (id, username, password) VALUES (1, 'admin', 'segredo123')"
    )
    conn.commit()


def login(conn: sqlite3.Connection, username: str, password: str) -> bool:
    cursor = conn.cursor()
    # Vulnerabilidade proposital: concatenação direta de entrada do usuário na query SQL (SQL Injection)
    query = f"SELECT id FROM users WHERE username = '{username}' AND password = '{password}'"
    cursor.execute(query)
    return cursor.fetchone() is not None


if __name__ == "__main__":
    connection = sqlite3.connect(":memory:")
    init_db(connection)
    print("Login válido:", login(connection, "admin", "segredo123"))
    print("Login inválido:", login(connection, "admin", "errada"))

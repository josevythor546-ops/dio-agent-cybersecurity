import sqlite3


def login(username: str, password: str):
    if not isinstance(username, str) or not isinstance(password, str):
        return None

    try:
        with sqlite3.connect("users.db") as conn:
            cursor = conn.cursor()
            cursor.execute(
                "SELECT * FROM users WHERE username = ? AND password = ?",
                (username, password),
            )
            return cursor.fetchone()
    except sqlite3.Error:
        # Em produção, registre o erro em um sistema seguro e não exponha detalhes.
        return None

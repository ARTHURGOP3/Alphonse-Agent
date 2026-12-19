"""LABORATÓRIO — código PROPOSITALMENTE VULNERÁVEL.

Serve só para praticar análise de segurança no seu próprio computador.
Não use este código em nenhum sistema real.

Uso:  python app.py
Usuários de teste: admin / admin123  e  maria / senha456
"""
import sqlite3


def get_connection(path=":memory:"):
    return sqlite3.connect(path)


def init_db(conn):
    conn.execute(
        "CREATE TABLE IF NOT EXISTS users ("
        "id INTEGER PRIMARY KEY, username TEXT, password TEXT)"
    )
    conn.executemany(
        "INSERT INTO users (username, password) VALUES (?, ?)",
        [("admin", "admin123"), ("maria", "senha456")],
    )
    conn.commit()


def login(conn, username, password):
    # Monta o SQL juntando o que a pessoa digitou.
    query = (
        "SELECT id, username FROM users "
        "WHERE username = '" + username + "' AND password = '" + password + "'"
    )
    return conn.execute(query).fetchone()


def main():
    conn = get_connection()
    init_db(conn)
    username = input("Usuário: ")
    password = input("Senha: ")
    user = login(conn, username, password)
    print(f"Bem-vindo, {user[1]}!" if user else "Usuário ou senha inválidos.")


if __name__ == "__main__":
    main()

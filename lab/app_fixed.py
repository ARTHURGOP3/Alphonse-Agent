"""LABORATÓRIO — versão corrigida de app.py.

Correções:
1. Consulta parametrizada: o que a pessoa digita é sempre DADO, nunca parte do SQL.
2. Senha guardada como hash lento com sal (scrypt), não em texto puro.
3. Mensagem de erro igual para usuário inexistente e senha errada.

Uso:  python app_fixed.py
Usuários de teste: admin / admin123  e  maria / senha456
"""
import hashlib
import hmac
import os
import sqlite3


def get_connection(path=":memory:"):
    return sqlite3.connect(path)


def hash_password(password, salt=None):
    salt = salt or os.urandom(16)
    digest = hashlib.scrypt(password.encode(), salt=salt, n=2**14, r=8, p=1)
    return salt.hex() + ":" + digest.hex()


def verify_password(password, stored):
    salt_hex, digest_hex = stored.split(":")
    candidate = hash_password(password, bytes.fromhex(salt_hex)).split(":")[1]
    return hmac.compare_digest(candidate, digest_hex)  # comparação em tempo constante


def init_db(conn):
    conn.execute(
        "CREATE TABLE IF NOT EXISTS users ("
        "id INTEGER PRIMARY KEY, username TEXT UNIQUE, password_hash TEXT)"
    )
    conn.executemany(
        "INSERT INTO users (username, password_hash) VALUES (?, ?)",
        [("admin", hash_password("admin123")), ("maria", hash_password("senha456"))],
    )
    conn.commit()


def login(conn, username, password):
    # Os "?" fazem o banco tratar a entrada como valor, nunca como comando.
    row = conn.execute(
        "SELECT id, username, password_hash FROM users WHERE username = ?",
        (username,),
    ).fetchone()
    if row and verify_password(password, row[2]):
        return row[0], row[1]
    return None


def main():
    conn = get_connection()
    init_db(conn)
    username = input("Usuário: ")
    password = input("Senha: ")
    user = login(conn, username, password)
    print(f"Bem-vindo, {user[1]}!" if user else "Usuário ou senha inválidos.")


if __name__ == "__main__":
    main()

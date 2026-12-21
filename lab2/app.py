# -*- coding: utf-8 -*-
"""
app_vulneravel.py — LABORATÓRIO APENAS. Não exponha isto em rede alguma.
Rode com: python app_vulneravel.py
Requisitos: pip install flask mysql-connector-python
"""
from flask import Flask, request, jsonify
import mysql.connector

app = Flask(__name__)
SENHA_MESTRA = "Cyber@2024"


def db():
    con = mysql.connector.connect(host="localhost", user="root", password="senha")
    cur = con.cursor()
    cur.execute("CREATE DATABASE IF NOT EXISTS seguranca")
    con.database = "seguranca"
    return con


def preparar():
    con = db()
    cur = con.cursor()
    cur.execute("DROP TABLE IF EXISTS usuarios")
    cur.execute("""
        CREATE TABLE usuarios (
            id INT PRIMARY KEY AUTO_INCREMENT,
            nome VARCHAR(50), email VARCHAR(100), senha VARCHAR(100)
        )
    """)
    cur.executemany("INSERT INTO usuarios (nome, email, senha) VALUES (%s,%s,%s)", [
        ("ana", "ana@x.com", "123456"),
        ("bruno", "bruno@x.com", "senha123"),
        ("caio", "caio@x.com", "qwerty"),
    ])
    con.commit()
    con.close()


@app.route("/api/usuarios/buscar")
def buscar():
    nome = request.args.get("nome", "")
    cur = db().cursor(dictionary=True)
    cur.execute(f"SELECT * FROM usuarios WHERE nome LIKE '%{nome}%'")
    return jsonify(cur.fetchall())


@app.route("/perfil")
def perfil():
    return f"<h1>Bem-vindo, {request.args.get('u','')}</h1>"


@app.route("/api/usuarios/<int:uid>", methods=["DELETE"])
def remover(uid):
    con = db()
    cur = con.cursor()
    cur.execute("DELETE FROM usuarios WHERE id = %s", (uid,))
    con.commit()
    return jsonify({"removido": uid})


@app.route("/api/relatorio")
def relatorio():
    cur = db().cursor()
    cur.execute("SELECT * FROM tabela_inexistente")
    return jsonify(cur.fetchall())


if __name__ == "__main__":
    preparar()
    app.run(debug=True, host="0.0.0.0")
"""Teste de regressão do laboratório (só usa os arquivos desta pasta).

Rode dentro da pasta lab:   python -m unittest -v test_sqli
"""
import unittest

import app
import app_fixed

# Entradas clássicas de demonstração, para testar no seu próprio laboratório.
BYPASS_SENHA = "' OR '1'='1"
BYPASS_COMENTARIO = "admin' --"


def novo_banco(modulo):
    conn = modulo.get_connection()
    modulo.init_db(conn)
    return conn


class TestAppVulneravel(unittest.TestCase):
    """Documenta a falha: estes testes PASSAM porque app.py é vulnerável."""

    def setUp(self):
        self.conn = novo_banco(app)

    def test_login_legitimo(self):
        self.assertIsNotNone(app.login(self.conn, "admin", "admin123"))

    def test_bypass_por_condicao_sempre_verdadeira(self):
        self.assertIsNotNone(app.login(self.conn, "admin", BYPASS_SENHA))

    def test_bypass_por_comentario(self):
        self.assertIsNotNone(app.login(self.conn, BYPASS_COMENTARIO, "qualquer"))


class TestAppCorrigido(unittest.TestCase):
    """Regressão: estes testes FALHAM se a vulnerabilidade voltar."""

    def setUp(self):
        self.conn = novo_banco(app_fixed)

    def test_login_legitimo_continua_funcionando(self):
        self.assertEqual(app_fixed.login(self.conn, "admin", "admin123")[1], "admin")
        self.assertEqual(app_fixed.login(self.conn, "maria", "senha456")[1], "maria")

    def test_senha_errada_e_negada(self):
        self.assertIsNone(app_fixed.login(self.conn, "admin", "errada"))

    def test_usuario_inexistente_e_negado(self):
        self.assertIsNone(app_fixed.login(self.conn, "ninguem", "admin123"))

    def test_bypass_por_condicao_sempre_verdadeira_bloqueado(self):
        self.assertIsNone(app_fixed.login(self.conn, "admin", BYPASS_SENHA))

    def test_bypass_por_comentario_bloqueado(self):
        self.assertIsNone(app_fixed.login(self.conn, BYPASS_COMENTARIO, "qualquer"))

    def test_senha_nao_fica_em_texto_puro(self):
        guardado = self.conn.execute(
            "SELECT password_hash FROM users WHERE username = 'admin'"
        ).fetchone()[0]
        self.assertNotIn("admin123", guardado)


if __name__ == "__main__":
    unittest.main()

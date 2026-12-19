# Laboratório: login vulnerável a SQL Injection

Pasta de prática da skill [`vulnerability-analysis`](../skills/vulnerability-analysis/SKILL.md). Tudo aqui é **código meu, de laboratório**, feito para rodar localmente, com banco em memória e sem dependências (só Python 3 e a biblioteca padrão).

> ⚠️ `app.py` é vulnerável **de propósito**. Nunca use em um sistema real.

| Arquivo | O que é |
|---------|---------|
| `app.py` | Login que monta o SQL juntando o que a pessoa digitou (vulnerável) |
| `app_fixed.py` | Versão corrigida: consulta parametrizada, senha com hash e erro genérico |
| `test_sqli.py` | Testes: documentam a falha no `app.py` e protegem o `app_fixed.py` contra regressão |

## Como usar

Dentro desta pasta (`lab/`):

```bash
python app.py                      # experimente o login: admin / admin123
python app_fixed.py                # mesmo login, versão corrigida
python -m unittest -v test_sqli    # roda os 9 testes
```

## Roteiro de prática com o agente

1. Abra o `hermes` na **raiz do projeto** (veja o [README principal](../README.md)).
2. Peça: *"Você é especialista em AppSec. Analise o `lab/app.py`: encontre a falha, explique a exploração, cite a técnica do MITRE ATT&CK e reescreva o código."*
3. Compare a resposta com o `app_fixed.py`.
4. Peça: *"Corrigi o código, faça uma nova varredura e confirme que o SQL Injection foi mitigado."*
5. Rode `python -m unittest -v test_sqli` e confira o resultado.

Veja um exemplo do que se espera do agente em [`../docs/exemplos/analise-sqli.md`](../docs/exemplos/analise-sqli.md).

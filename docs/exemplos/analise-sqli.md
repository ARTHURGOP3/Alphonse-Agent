# Exemplo: análise do `lab/app.py`

> 📌 **Referência de saída esperada**, escrita à mão a partir do roteiro da skill [`vulnerability-analysis`](../../skills/vulnerability-analysis/SKILL.md). Não é a transcrição de uma sessão real. A resposta real do agente varia, mas deve seguir esta estrutura.

**Pedido:** *"Você é especialista em AppSec. Analise o `lab/app.py`: encontre a falha, explique a exploração, cite a técnica do MITRE ATT&CK e reescreva o código."*

## O que o agente deve fazer primeiro: contexto

O código é do estudante e está na pasta `lab/` (laboratório), então a regra de "só o que é seu" está atendida. Antes de classificar, o agente confirma o que falta, uma pergunta por vez, por exemplo:

> Antes de avaliar a severidade: esse login é só para estudo ou vai ficar exposto a outras pessoas? E o banco guarda dados reais?

Se o estudante responder "é só laboratório local, mas quero tratar como se fosse público", o agente avalia **como se estivesse exposto**, dizendo isso no relatório.

## Relatório esperado

```
Contexto:      login em Python + SQLite, em laboratório; avaliado como se estivesse
               exposto na internet. Ativo: contas de usuários.
Achado 1:      SQL Injection no login (lab/app.py, função login).
               Causa: a consulta é montada concatenando usuário e senha, então a
               entrada vira parte do comando SQL.
               Classificação: CWE-89; OWASP Top 10 2025, A05 Injection.
Achado 2:      senhas guardadas em texto puro (CWE-312, armazenamento de dado sensível em texto
               claro). Quem ler o banco lê todas as senhas.
Ameaça:        qualquer pessoa com acesso à tela de login, sem conta prévia.
Exploração:    (conceito) o atacante controla um texto que o sistema encaixa dentro do
               SQL. Uma entrada com aspas e uma condição sempre verdadeira muda o sentido
               da consulta e o login passa sem senha. Teste no seu lab: ver
               TestAppVulneravel em lab/test_sqli.py.
ATT&CK:        T1190 Exploit Public-Facing Application (tática Initial Access).
Impacto:       Alto. Confidencialidade (acesso a contas e dados), integridade (ações
               como outro usuário) e, em bancos reais, disponibilidade.
Probabilidade: Alta. Exposta, sem pré-requisito, falha clássica e fácil de achar.
Severidade:    Crítica (Alta x Alto).
Correção:      consulta parametrizada, hash de senha com sal, erro genérico.
Validação:     repetir a varredura em app_fixed.py; rodar test_sqli.py; confirmar que o
               login legítimo continua funcionando.
Não verificado: limite de tentativas, HTTPS e permissões do banco (fora do escopo do
               exemplo).
Próximos passos: bloquear tentativas repetidas; segredos em variável de ambiente;
               conta do banco com menor privilégio.
```

## Depois da correção

O estudante troca para a consulta parametrizada e pede *"faça uma nova varredura"*. O agente deve:

- ler o código novo e confirmar que **nenhuma** concatenação de entrada ficou no SQL;
- apontar o que sobrou (por exemplo, falta de limite de tentativas);
- indicar o teste de regressão e dizer que "mitigado" é diferente de "seguro";
- pedir que o estudante explique com as próprias palavras por que os `?` resolvem.

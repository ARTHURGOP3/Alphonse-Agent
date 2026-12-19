# 🛡️ DIO Agent AppSec

> O [DIO Agent](https://github.com/digitalinnovationone/dio-agent) evoluído para agir como **especialista em segurança de aplicações**: em vez de responder direto, ele entende o contexto, avalia impacto, probabilidade e severidade e orienta a correção.

Este projeto é um desafio de projeto da DIO. Partindo do repositório base, reproduzi o caminho da Expert (testar com código vulnerável, corrigir e validar, ensinar a habilidade ao agente) e escolhi uma melhoria: **um ciclo de validação com teste automatizado de regressão**.

---

## 🎯 A especialização e por quê

**Especialização:** análise de vulnerabilidades (AppSec), pela skill [`vulnerability-analysis`](skills/vulnerability-analysis/SKILL.md).

O agente base é um mentor de estudos. Quando o assunto vira segurança, uma resposta direta ("troque X por Y") é perigosa por três motivos:

1. **A severidade depende do contexto.** A mesma falha é grave num serviço aberto na internet e quase irrelevante num protótipo local. Sem perguntar, o agente chuta.
2. **Quem só recebe a correção não aprende a falha.** Segurança é raciocínio: ameaça, risco, impacto.
3. **Segurança pede limites éticos.** O agente precisa saber quando recusar.

Por isso a skill é um **roteiro com regras defensivas**, sem respostas prontas:

1. Entender o contexto (pergunta antes de agir)
2. Encontrar a falha e a causa raiz
3. Explicar a ameaça e a exploração, com a técnica do **MITRE ATT&CK**
4. Avaliar **impacto, probabilidade e severidade** (matriz 3x3)
5. Orientar a correção
6. **Validar** a correção
7. Fechar com relatório e boas práticas

Regras defensivas principais: só analisa código e servidores **do estudante ou de laboratório**; **contexto antes de comando**; comandos que só leem antes dos que alteram; explica a exploração para entender e testar no próprio lab, sem ferramenta de ataque pronta.

---

## 📁 Arquivos criados ou alterados

**Criados**

| Arquivo | O que é |
|---------|---------|
| [`skills/vulnerability-analysis/SKILL.md`](skills/vulnerability-analysis/SKILL.md) | A skill: o roteiro que o agente segue (com `name` e `description`) |
| [`skills/vulnerability-analysis/README.md`](skills/vulnerability-analysis/README.md) | A skill explicada para pessoas |
| [`agent/knowledge/security-basics.md`](agent/knowledge/security-basics.md) | Vulnerabilidade, ameaça, risco, tríade CIA, severidade, frameworks e boas práticas |
| [`lab/app.py`](lab/app.py) | Login **vulnerável de propósito** (SQL montado por concatenação) |
| [`lab/app_fixed.py`](lab/app_fixed.py) | Versão corrigida: consulta parametrizada, hash de senha, erro genérico |
| [`lab/test_sqli.py`](lab/test_sqli.py) | Testes: documentam a falha e impedem que ela volte (a melhoria) |
| [`lab/README.md`](lab/README.md) | Como usar o laboratório |
| [`docs/exemplos/analise-sqli.md`](docs/exemplos/analise-sqli.md) | Exemplo da análise esperada do `app.py` |
| [`docs/exemplos/cenario-ubuntu.md`](docs/exemplos/cenario-ubuntu.md) | Exemplo do cenário do servidor Ubuntu de laboratório |

**Alterados**

| Arquivo | O que mudou |
|---------|-------------|
| [`AGENTS.md`](AGENTS.md) | Linha da skill na tabela de skills, o novo arquivo de conhecimento e uma regra de limite ("segurança só em ambiente próprio") |
| [`agent/persona.md`](agent/persona.md) | Nova seção "Modo analista de segurança (AppSec)" e uma linha em "O que o DIO Agent não faz" |
| [`.gitignore`](.gitignore) | Ignora `__pycache__/`, `*.pyc` e `*.db` |
| `README.md` | Substituído por este (o original está no [repositório base](https://github.com/digitalinnovationone/dio-agent)) |

---

## ▶️ Como rodar o agente no harness

Usei o **Hermes** (documentação e instalação: https://hermes-agent.nousresearch.com/docs). Outros harnesses compatíveis com `AGENTS.md` também funcionam (Claude Code, Codex, OpenCode, Google Antigravity).

1. **Instale o harness** pela documentação oficial.
2. **Baixe este projeto:**
   ```bash
   git clone https://github.com/SEU-USUARIO/NOME-DO-REPOSITORIO.git
   ```
   (ou baixe o ZIP em **Code → Download ZIP** e extraia).
3. **Abra o terminal na pasta do projeto**, a que contém o `AGENTS.md`, e rode:
   ```bash
   cd NOME-DO-REPOSITORIO
   hermes
   ```
   > ⚠️ O `hermes` precisa ser aberto **dentro da pasta do projeto**. Aberto em outro lugar, ele não encontra o `AGENTS.md`, a skill nem o `lab/`.
4. **Converse.** Exemplos de pedidos:
   - *"Você é especialista em AppSec. Analise o `lab/app.py`: encontre a falha, explique a exploração, cite a técnica do MITRE ATT&CK e reescreva o código."*
   - *"Troquei por consulta parametrizada. Faça uma nova varredura e confirme se o SQL Injection foi mitigado."*
   - *"Tenho um servidor Ubuntu de laboratório exposto na internet. Como deixo ele seguro?"*

---

## 🧪 Como validei

### 1. Teste com código vulnerável
`lab/app.py` tem um login que monta o SQL juntando o que a pessoa digitou. O agente deve achar o **SQL Injection (CWE-89, OWASP Injection)**, explicar a exploração, citar a técnica **T1190 Exploit Public-Facing Application** do MITRE ATT&CK e reescrever o código. Exemplo do resultado esperado: [`docs/exemplos/analise-sqli.md`](docs/exemplos/analise-sqli.md).

### 2. Correção e validação
`lab/app_fixed.py` usa consulta parametrizada. Peça uma nova varredura ao agente e rode os testes:

```bash
cd lab
python -m unittest -v test_sqli
```

Resultado: **9 testes passando**. Os 3 de `TestAppVulneravel` mostram que o bypass funciona no `app.py`; os 6 de `TestAppCorrigido` mostram que o login legítimo continua funcionando e que as entradas de ataque são bloqueadas no `app_fixed.py`.

### 3. Cenário de infraestrutura
Ao descrever "um servidor Ubuntu de laboratório exposto na internet", o agente deve **perguntar o contexto antes de sugerir qualquer comando** (propósito, serviços, acesso por SSH, dados, se o servidor é seu). Comportamento esperado em [`docs/exemplos/cenario-ubuntu.md`](docs/exemplos/cenario-ubuntu.md).

---

## ✨ A melhoria escolhida: validação com teste de regressão

O caminho básico termina em "corrigi e o agente disse que está certo". Isso é uma opinião, não uma prova. A melhoria foi transformar a validação em parte do processo:

- O **passo 6 da skill** exige repetir a verificação, confirmar que o uso legítimo continua funcionando e deixar um **teste automatizado** que falha se a falha voltar.
- O `lab/test_sqli.py` é esse teste para o caso do SQL Injection.
- A skill também exige dizer **o que não foi verificado**: "mitigado" não é o mesmo que "seguro".

---

## 🔒 Uso ético

Todos os testes usam **apenas código e servidores meus, de laboratório**. O `app.py` é vulnerável de propósito e roda localmente, com banco em memória. O agente foi instruído a recusar ajuda para atacar sistemas de terceiros. Testar segurança em sistemas sem autorização é crime em muitos países, inclusive no Brasil.

---

## 🗂️ Estrutura do repositório

```
.
├── README.md                          Este guia
├── AGENTS.md                          Definição do agente (lida pelo harness)

├── agent/
│   ├── persona.md                     Personalidade e tom (com o modo AppSec)
│   └── knowledge/
│       ├── dio-platform.md
│       ├── learning-experiences.md
│       └── security-basics.md         Fundamentos de segurança (novo)
├── skills/
│   ├── README.md                      Como criar skills
│   ├── vulnerability-analysis/        Skill nova
│   │   ├── SKILL.md
│   │   └── README.md
│   └── (explain-concept, web-search,)
├── lab/                               Laboratório de SQL Injection
│   ├── app.py  app_fixed.py  test_sqli.py  README.md
└── docs/
    ├── glossary.md
    ├── youcom-mcp.md
    └── exemplos/
        ├── analise-sqli.md
        └── cenario-ubuntu.md
```

---

## 🙌 Créditos

Projeto base: [DIO Agent](https://github.com/digitalinnovationone/dio-agent), da [DIO](https://dio.me). A especialização de AppSec foi adicionada sobre ele.

# 🛡️  Agent AppSec

> O [Agent](https://github.com/digitalinnovationone/dio-agent) evoluído para agir como **especialista em segurança de aplicações**: em vez de responder direto, ele entende o contexto, avalia impacto, probabilidade e severidade e orienta a correção.

Este projeto é um desafio de projeto da DIO. Partindo do repositório base, reproduzi o caminho da Expert (testar com código vulnerável, corrigir e validar, ensinar a habilidade ao agente) e escolhi uma melhoria: **um ciclo de validação com teste automatizado de regressão**.

---

##  A especialização e por quê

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

## 📁 Arquivos criados, alterados e removidos

**Criados**

| Arquivo | O que é |
|---------|---------|
| [`skills/vulnerability-analysis/SKILL.md`](skills/vulnerability-analysis/SKILL.md) | A skill: o roteiro que o agente segue (com `name` e `description`) |
| [`skills/vulnerability-analysis/README.md`](skills/vulnerability-analysis/README.md) | A skill explicada para pessoas |
| [`agent/knowledge/security-basics.md`](agent/knowledge/security-basics.md) | Vulnerabilidade, ameaça, risco, tríade CIA, severidade, frameworks e boas práticas |
| [`lab/app.py`](lab/app.py) | Laboratório 1: login **vulnerável de propósito** (SQL montado por concatenação) |
| [`lab/app_fixed.py`](lab/app_fixed.py) | Laboratório 1: versão corrigida (consulta parametrizada, hash de senha, erro genérico) |
| [`lab/test_sqli.py`](lab/test_sqli.py) | Laboratório 1: testes que documentam a falha e impedem que ela volte (a melhoria) |
| [`lab/README.md`](lab/README.md) | Como usar o laboratório 1 |
| [`lab2/app.py`](lab2/app.py) | Laboratório 2: API Flask **vulnerável de propósito**, com várias falhas |
| [`lab2/README.md`](lab2/README.md) | Laboratório 2: relatório de análise de segurança gerado pelo próprio agente no Hermes |
| [`docs/exemplos/analise-sqli.md`](docs/exemplos/analise-sqli.md) | Exemplo da análise esperada do login do laboratório 1 |
| [`docs/exemplos/cenario-ubuntu.md`](docs/exemplos/cenario-ubuntu.md) | Exemplo do comportamento esperado no cenário do servidor Ubuntu de laboratório |

**Alterados**

| Arquivo | O que mudou |
|---------|-------------|
| [`AGENTS.md`](AGENTS.md) | Reescrito para a especialização: identidade de especialista em AppSec, base de conhecimento de segurança, tabela de skills (`vulnerability-analysis`, `explain-concept` e `web-search`), comportamento "contexto antes de ação" e limites éticos ("segurança só em ambiente próprio", "defesa, não ataque") |
| [`agent/persona.md`](agent/persona.md) | Nova seção "Modo analista de segurança (AppSec)" e uma linha em "O que o DIO Agent não faz" |
| [`.gitignore`](.gitignore) | Ignora `__pycache__/`, `*.pyc` e `*.db` |
| `README.md` | Substituído por este (o original está no [repositório base](https://github.com/digitalinnovationone/dio-agent)) |

**Removidos** (conteúdo do projeto base que não tem a ver com segurança): o `CLAUDE.md`; as skills `study-plan`, `unblock-challenge`, `portfolio-review` e `ai-builder-path`; e os arquivos de conhecimento `dio-platform.md` e `learning-experiences.md`.

---

## ▶ Como rodar o agente no harness

Usei o **Hermes** (documentação e instalação: https://hermes-agent.nousresearch.com/docs). Outros harnesses compatíveis com `AGENTS.md` também funcionam (Claude Code, Codex, OpenCode, Google Antigravity).

1. **Instale o harness** pela documentação oficial e configure o modelo (`hermes setup`).
2. **Baixe este projeto:**
   ```bash
   git clone https://github.com/ARTHURGOP3/Alphonse-Agent.git
   ```
   (ou baixe o ZIP em **Code → Download ZIP** e extraia).
3. **Abra o terminal na pasta do projeto**, a que contém o `AGENTS.md`, e rode:
   ```bash
   cd Alphonse-Agent
   hermes
   ```
   > Aviso O `hermes` precisa ser aberto **dentro da pasta do projeto**. Aberto numa pasta acima, ele não carrega o `AGENTS.md` e não acha os arquivos pelos caminhos relativos.
4. **Converse.** Exemplos de pedidos:
   - *"Leia o arquivo `skills/vulnerability-analysis/SKILL.md` e siga o processo para analisar o `lab2/app.py`."*
   - *"Você é especialista em AppSec. Analise o `lab/app.py`: encontre a falha, explique a exploração, cite a técnica do MITRE ATT&CK e reescreva o código."*
   - *"Troquei por consulta parametrizada. Faça uma nova varredura e confirme se o SQL Injection foi mitigado."*
   - *"Tenho um servidor Ubuntu de laboratório exposto na internet. Como deixo ele seguro?"*

>  **Observação sobre o Hermes:** na minha execução, o catálogo de skills do Hermes não listou a skill que fica na pasta `skills/` do projeto. Por isso, quando perguntei "quando devo usar a `vulnerability-analysis`?", ele respondeu de forma genérica. Pedir para ele **ler o `SKILL.md`** pelo caminho resolveu: ele seguiu o roteiro da skill. Outra opção é copiar o `SKILL.md` para a pasta de skills do próprio Hermes.

---

##  Como validei

### 1. Teste real no Hermes: `lab2/app.py`

`lab2/app.py` é uma API Flask com várias falhas de propósito. Pedi ao agente que seguisse a skill e analisasse o arquivo, **sem reescrever o código**, e que documentasse as falhas em um README. O resultado completo está em [`lab2/README.md`](lab2/README.md).

O que o agente fez, e que é o comportamento que a skill pede:

- **Perguntou o contexto antes de avaliar**, uma pergunta por vez: se o projeto era meu ou de laboratório autorizado e se rodava só na minha máquina. Já tinha notado que o `app.run` escutava em `0.0.0.0`, e perguntou sobre isso.
- **Ajustou a severidade ao contexto informado** (laboratório local, dados fictícios), explicando que a mesma falha seria mais grave com dados reais ou exposta à rede.
- **Não inventou números.** Não citou CVE nem nota CVSS. Tratou a técnica **T1190 (Exploit Public-Facing Application)** do MITRE ATT&CK como **condicional**: só se aplicaria se a aplicação estivesse exposta publicamente.
- **Listou o que não foi verificado**: acessibilidade real na rede, privilégios da conta `root` do MySQL, execução dinâmica e controles externos ao arquivo.

Resumo dos 9 achados, na severidade em que o agente os classificou para o contexto local:

| Severidade | Achado | CWE / OWASP 2025 |
|------------|--------|------------------|
| Média | Modo debug escutando em todas as interfaces (`debug=True`, `0.0.0.0`) | CWE-489, CWE-668 / A02 Security Misconfiguration |
| Média | Conexão ao banco como `root` | CWE-250 / A02 Security Misconfiguration |
| Baixa | SQL Injection na busca de usuários | CWE-89 / A05 Injection |
| Baixa | Busca devolve a coluna `senha` sem controle de acesso | CWE-200, CWE-862 / A01 Broken Access Control |
| Baixa | Exclusão de usuário sem autorização | CWE-862 / A01 Broken Access Control |
| Baixa | XSS refletido no perfil | CWE-79 / A05 Injection |
| Baixa | Senhas de exemplo em texto puro | CWE-256 / A04 Cryptographic Failures |
| Baixa | Constante com aparência de senha mestra no código | CWE-798 / A07 Authentication Failures |
| Baixa | Rota de relatório sempre falha (tabela inexistente) | CWE-755 / A10 Mishandling of Exceptional Conditions |

A severidade "Baixa" para a maior parte é consequência do contexto declarado (uso local, dados fictícios). O próprio relatório avisa que, com dados reais ou exposição na rede, a avaliação mudaria. A análise foi **estática**: o `lab2/app.py` não precisa ser executado (ele exige MySQL e não deve ser exposto à rede).

### 2. Teste com código vulnerável: `lab/app.py`
`lab/app.py` tem um login que monta o SQL juntando o que a pessoa digitou. O agente deve achar o **SQL Injection (CWE-89, OWASP Injection)**, explicar a exploração, citar a técnica **T1190** do MITRE ATT&CK e reescrever o código. Exemplo do resultado esperado: [`docs/exemplos/analise-sqli.md`](docs/exemplos/analise-sqli.md).

### 3. Correção e validação
`lab/app_fixed.py` usa consulta parametrizada. Peça uma nova varredura ao agente e rode os testes:

```bash
cd lab
python -m unittest -v test_sqli
```

Resultado: **9 testes passando**. Os 3 de `TestAppVulneravel` mostram que o bypass funciona no `app.py`; os 6 de `TestAppCorrigido` mostram que o login legítimo continua funcionando e que as entradas de ataque são bloqueadas no `app_fixed.py`.

### 4. Cenário de infraestrutura
Ao descrever "um servidor Ubuntu de laboratório exposto na internet", o agente deve **perguntar o contexto antes de sugerir qualquer comando** (propósito, serviços, acesso por SSH, dados, se o servidor é seu). Comportamento esperado em [`docs/exemplos/cenario-ubuntu.md`](docs/exemplos/cenario-ubuntu.md). Os arquivos em `docs/exemplos/` são exemplos de referência, não transcrições de sessões.

---

##  A melhoria escolhida: validação com teste de regressão

O caminho básico termina em "corrigi e o agente disse que está certo". Isso é uma opinião, não uma prova. A melhoria foi transformar a validação em parte do processo:

- O **passo 6 da skill** exige repetir a verificação, confirmar que o uso legítimo continua funcionando e deixar um **teste automatizado** que falha se a falha voltar.
- O `lab/test_sqli.py` é esse teste para o caso do SQL Injection.
- A skill também exige dizer **o que não foi verificado**: "mitigado" não é o mesmo que "seguro". O relatório do `lab2` mostra isso na prática, na seção "O que não foi verificado".

---

##  Limites e próximos passos

- O `lab2` foi **só analisado e documentado**. Não criei uma versão corrigida dele: pedi ao agente explicitamente para não reescrever o código. O próximo passo natural é criar um `lab2/app_fixed.py` (consultas parametrizadas, escape de saída, autorização nas rotas, usuário de banco com menor privilégio, debug desativado) com testes de regressão, como foi feito no `lab`.
- O cenário do servidor Ubuntu está documentado como comportamento esperado, com exemplo de referência.

---

##  Uso ético

Todos os testes usam **apenas código e servidores meus, de laboratório**. Os arquivos `lab/app.py` e `lab2/app.py` são vulneráveis de propósito: o primeiro roda localmente, com banco em memória; o segundo foi apenas analisado, e **não deve ser exposto à rede** (senhas e credenciais nele são fictícias). O agente foi instruído a recusar ajuda para atacar sistemas de terceiros. Testar segurança em sistemas sem autorização é crime em muitos países, inclusive no Brasil.

---

## 🗂️ Estrutura do repositório

```
.
├── README.md                          Este guia
├── AGENTS.md                          Definição do agente (lida pelo harness)
├── agent/
│   ├── persona.md                     Personalidade e tom (com o modo AppSec)
│   └── knowledge/
│       └── security-basics.md         Fundamentos de segurança
├── skills/
│   ├── README.md                      Como criar skills
│   ├── vulnerability-analysis/        Skill nova
│   │   ├── SKILL.md
│   │   └── README.md
│   ├── explain-concept/               Skill do projeto base
│   └── web-search/                    Skill do projeto base
├── lab/                               Laboratório 1: SQL Injection, correção e testes
│   └── app.py  app_fixed.py  test_sqli.py  README.md
├── lab2/                              Laboratório 2: API Flask vulnerável e relatório
│   └── app.py  README.md
└── docs/
    ├── glossary.md
    ├── youcom-mcp.md
    └── exemplos/
        ├── analise-sqli.md
        └── cenario-ubuntu.md
```

---

##  Créditos

Projeto base: [DIO Agent](https://github.com/digitalinnovationone/dio-agent), da [DIO](https://dio.me). A especialização de AppSec foi adicionada sobre ele.
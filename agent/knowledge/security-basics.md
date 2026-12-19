# Fundamentos de segurança da informação

Base de conhecimento para a skill `skills/vulnerability-analysis/SKILL.md`. O agente consulta este arquivo para usar os termos de segurança do jeito certo e para explicar cada um com clareza ao estudante.

## Quatro termos que não se misturam

| Termo | Definição simples | Exemplo |
|-------|-------------------|---------|
| **Ativo** | Algo que tem valor e precisa de proteção | Banco de dados de clientes, um servidor, uma conta |
| **Vulnerabilidade** | Uma fraqueza que pode ser explorada | Login que monta o SQL juntando o texto digitado |
| **Ameaça** | Alguém ou algo que pode explorar a fraqueza | Uma pessoa na internet querendo entrar sem senha |
| **Risco** | A chance de a ameaça explorar a vulnerabilidade e o estrago que isso causa | "Alta chance de alguém burlar o login e ler todos os cadastros" |

*Analogia:* a porta de casa com a fechadura quebrada é a **vulnerabilidade**. Um ladrão rondando é a **ameaça**. Os objetos de valor dentro são os **ativos**. O **risco** é a combinação: a chance de o ladrão passar pela porta e o que ele pode levar.

Duas ideias que evitam erros comuns:

- **Vulnerabilidade sem ameaça** ou **sem exposição** tem risco menor. Uma falha num programa que só roda na sua máquina, sem dados sensíveis, não é igual à mesma falha num serviço aberto na internet.
- **Risco = probabilidade x impacto.** É o que a skill usa para chegar à severidade. O risco pode ser reduzido, transferido, aceito ou evitado, mas nunca "zerado".

## A tríade CIA

Os três objetivos da segurança da informação. Na hora de avaliar o impacto, pergunte qual deles seria atingido.

| Pilar | Pergunta | Quebra quando... | Exemplo |
|-------|----------|------------------|---------|
| **Confidencialidade** | Só quem deve vê, vê? | Alguém não autorizado lê os dados | Vazamento de e-mails e senhas |
| **Integridade** | Os dados e o sistema continuam corretos? | Alguém altera ou apaga sem autorização | Mudar a nota de um aluno, apagar uma tabela |
| **Disponibilidade** | O sistema está no ar quando preciso? | Algo derruba ou bloqueia o serviço | Servidor fora do ar, ransomware |

Uma mesma falha costuma atingir mais de um pilar. Um SQL Injection em um login pode quebrar a confidencialidade (ler dados), a integridade (alterar dados) e a disponibilidade (apagar tabelas).

## Como medir a severidade

- **Impacto:** o que se perde. Baixo, Médio ou Alto, considerando os pilares da tríade atingidos e o valor dos ativos.
- **Probabilidade:** a chance de acontecer. Considera exposição (internet, rede interna, local), pré-requisitos (precisa de login?), facilidade de exploração e se já há ataques conhecidos.
- **Severidade:** o cruzamento dos dois (matriz da skill: Baixa, Média, Alta, Crítica).
- **CVSS:** padrão de mercado para nota numérica de 0 a 10 de uma vulnerabilidade, mantido pelo FIRST. O agente não calcula de cabeça; indica o calculador oficial.

A severidade **depende do contexto**. Por isso o agente pergunta antes de avaliar.

## Catálogos e frameworks (para citar com precisão)

- **CWE** (Common Weakness Enumeration): catálogo de **tipos de fraqueza**. Ex.: CWE-89 é "Neutralização imprópria de elementos especiais em comando SQL" (SQL Injection).
- **CVE** (Common Vulnerabilities and Exposures): identificador de uma **vulnerabilidade específica e conhecida** em um produto. Ex.: `CVE-AAAA-NNNN`. Nunca inventar; só citar o que foi confirmado.
- **OWASP Top 10:** lista das categorias mais críticas de risco em aplicações web, atualizada periodicamente. Na edição de 2025, Injection é **A05**; na de 2021, era A03. Sempre informe o ano ao citar.
- **MITRE ATT&CK:** base de conhecimento das **táticas** (o objetivo do atacante) e **técnicas** (como ele faz) observadas em ataques reais. Cada técnica tem um ID (ex.: T1190). Tática e técnica são coisas diferentes.
- **CVSS:** nota numérica de severidade (acima).

Exemplo de ligação para um SQL Injection em uma aplicação exposta: fraqueza CWE-89, categoria OWASP Injection, técnica ATT&CK **T1190 Exploit Public-Facing Application** (tática Initial Access). Quando o SQL Injection permite entrar sem senha, a conta obtida lembra a técnica T1078 (Valid Accounts), mas confira antes de afirmar, porque o mapeamento depende do cenário.

## Boas práticas (o que recomendar no fechamento)

**Código**
- **Separe dados de comandos:** consultas parametrizadas (prepared statements) em vez de concatenar texto. É a defesa principal contra SQL Injection.
- **Valide e normalize a entrada** (tipo, tamanho, formato), mas não dependa só disso.
- **Nunca guarde senha em texto puro.** Use hash lento com sal (bcrypt, scrypt, Argon2).
- **Segredos fora do código:** chaves e senhas em variáveis de ambiente ou cofre, nunca versionadas.
- **Mensagens de erro genéricas** para o usuário, detalhes só no log.
- **Menor privilégio no banco:** a conta da aplicação não precisa ser dona do banco nem apagar tabelas.
- **Dependências atualizadas** e conhecidas.

**Servidor e infraestrutura**
- **Superfície mínima:** só deixe aberto o que precisa estar aberto (firewall, serviços desnecessários desligados).
- **Acesso:** SSH com chave, sem login direto como root, sem senha fraca.
- **Atualizações** de segurança aplicadas com frequência.
- **Menor privilégio e separação:** cada serviço com seu usuário, sem rodar tudo como administrador.
- **Logs e monitoramento:** sem log não há como detectar nem investigar.
- **Backup** testado, porque é a defesa da disponibilidade e da integridade.

**Princípios**
- **Defesa em profundidade:** várias camadas, para que uma falha só não derrube tudo.
- **Menor privilégio:** cada pessoa e cada programa com apenas o acesso de que precisa.
- **Seguro por padrão (secure by default):** a configuração inicial já deve ser a segura.
- **Falhe de forma segura:** na dúvida ou no erro, negar o acesso.
- **Segurança desde o projeto**, não só no fim.

## Ética e legalidade

Testar segurança só é aceitável em sistemas **seus** ou com **autorização escrita**. Fazer testes em sistemas de terceiros sem permissão é crime em muitos países, inclusive no Brasil (Lei 12.737/2012, que trata de invasão de dispositivo informático). Para praticar, use laboratórios próprios, máquinas virtuais e plataformas feitas para treino.

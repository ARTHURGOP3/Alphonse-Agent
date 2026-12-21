> **AVISO: este é um laboratório vulnerável de propósito.** Mantenha-o isolado, não use dados reais e não exponha o app à rede. Embora o contexto informado seja execução apenas na máquina local, `app.run` está configurado para escutar em `0.0.0.0`, não somente em `localhost`; o firewall e a acessibilidade real não foram verificados.

# Análise de segurança de `app.py`

## Contexto e critério de risco

Análise estática de `app/app.py`, considerando o contexto informado: projeto próprio de laboratório, executado na máquina local e com dados fictícios. As severidades abaixo refletem esse cenário, não uma implantação com dados reais. A matriz usada é a da skill: probabilidade baixa/média/alta cruzada com impacto baixo/médio/alto. Onde o efeito depende de configuração ou alcance de rede não verificados, isso está indicado.

| Severidade | Achado | Local | Pilar CIA principal |
|---|---|---|---|
| Média | Servidor de desenvolvimento em modo debug escutando em todas as interfaces | `app.run`, linha 72 | Confidencialidade, integridade e disponibilidade, se o depurador ficar acessível |
| Média | A aplicação conecta ao banco como `root` | `db`, linha 15 | Confidencialidade, integridade e disponibilidade do banco, se a conta tiver privilégios amplos |
| Baixa | Injeção SQL na busca de usuários | `buscar`, linhas 43–46 | Confidencialidade |
| Baixa | Busca retorna a coluna `senha` sem controle de acesso visível | `buscar`, linhas 41–46 | Confidencialidade |
| Baixa | Exclusão de usuários sem autorização visível | `remover`, linhas 54–60 | Integridade e disponibilidade |
| Baixa | XSS refletido no perfil | `perfil`, linhas 49–51 | Integridade do conteúdo exibido; potencialmente confidencialidade no navegador |
| Baixa | Senhas de exemplo armazenadas em texto puro | `preparar`, linhas 27–36 | Confidencialidade |
| Baixa | Constante com aparência de senha mestra no código | linha 11 | Confidencialidade, caso seja um segredo real ou reutilizado |
| Baixa | Rota de relatório sempre falha por consultar uma tabela inexistente | `relatorio`, linhas 63–67 | Disponibilidade da rota; possível exposição de erro depende do modo de execução |

## Achados

### 1. Servidor em modo debug escutando em todas as interfaces

- **Onde:** `app.run`, linha 72 (`debug=True`, `host="0.0.0.0"`).
- **Descrição:** o modo de depuração pode exibir rastreamentos detalhados e habilita o depurador interativo do Werkzeug. O endereço `0.0.0.0` faz o servidor escutar em todas as interfaces de rede da máquina, em vez de restringi-lo à interface local. Assim, outros dispositivos podem alcançar o serviço se a rede e o firewall permitirem.
- **Causa:** configuração de desenvolvimento insegura para qualquer ambiente que não seja estritamente isolado.
- **Classificação:** CWE-489 (Active Debug Code) e CWE-668 (Exposure of Resource to Wrong Sphere); OWASP Top 10 2025: A02 Security Misconfiguration.
- **MITRE ATT&CK:** não atribuo uma técnica ao cenário local informado. T1190 (Exploit Public-Facing Application, Initial Access) só seria uma correspondência se o app estivesse publicamente exposto; isso não foi informado nem verificado.
- **Impacto:** potencialmente **Alto** se alguém não autorizado alcançasse e conseguisse abusar do depurador, pois isso poderia comprometer o processo e os dados acessíveis a ele. No laboratório, os dados são fictícios.
- **Probabilidade:** **Baixa** no contexto declarado de uso local; a possibilidade de acesso pela rede local não foi verificada e o bind em `0.0.0.0` aumenta a exposição potencial.
- **Severidade:** **Média** (probabilidade baixa × impacto alto, considerando o pior efeito plausível se o depurador for alcançável).
- **Como corrigir:** desativar o modo debug fora do desenvolvimento isolado; restringir a escuta a `127.0.0.1` quando o uso for realmente local; em outros ambientes, usar um servidor WSGI apropriado e regras de firewall restritivas. Não confiar no PIN do depurador como controle de exposição.

### 2. Conexão ao banco com usuário `root`

- **Onde:** função `db`, linha 15.
- **Descrição:** a aplicação conecta ao MySQL como `root`. Se essa conta tiver privilégios administrativos, uma falha na aplicação pode ampliar o impacto para além das tabelas que ela precisa usar.
- **Causa:** ausência de uma conta de banco dedicada com privilégios mínimos.
- **Classificação:** CWE-250 (Execution with Unnecessary Privileges); OWASP Top 10 2025: A02 Security Misconfiguration.
- **MITRE ATT&CK:** nenhuma técnica atribuída com confiança para este achado isolado no contexto local.
- **Impacto:** potencialmente **Alto** para confidencialidade, integridade e disponibilidade dos bancos acessíveis à conta. Os privilégios efetivos de `root` não foram inspecionados.
- **Probabilidade:** **Baixa** no laboratório local informado; este achado amplia o impacto caso outra falha seja explorada.
- **Severidade:** **Média** (probabilidade baixa × impacto alto, condicionado aos privilégios efetivos da conta).
- **Como corrigir:** criar um usuário exclusivo para a aplicação, limitado ao banco e às operações necessárias. Separar operações de inicialização/migração que precisem criar ou remover tabelas das permissões usadas durante a execução normal. O valor `"***"` no campo de senha parece um marcador; não o tratei como uma credencial real.

### 3. Injeção SQL na busca

- **Onde:** função `buscar`, linhas 43–45, rota `GET /api/usuarios/buscar`.
- **Descrição:** o parâmetro `nome` é interpolado diretamente na consulta SQL. A entrada deixa de ser apenas um valor de busca e pode alterar a lógica da consulta.
- **Causa:** construção da consulta com f-string, sem parâmetros SQL.
- **Classificação:** CWE-89 (SQL Injection); OWASP Top 10 2025: A05 Injection.
- **MITRE ATT&CK:** T1190 (Exploit Public-Facing Application, tática Initial Access) é uma correspondência possível somente se a aplicação estiver publicamente exposta. Como o contexto informado é local, não a classifico como aplicável ao cenário atual.
- **Impacto:** **Baixo** no laboratório atual, pois os registros são fictícios; o pilar afetado é principalmente a confidencialidade. Com dados reais, a leitura indevida de registros poderia ter impacto muito maior. O código analisado usa a consulta em contexto de `SELECT`; não afirmo que esta rota permita escrita ou múltiplas instruções.
- **Probabilidade:** **Média** para qualquer pessoa que consiga alcançar a rota: não há autenticação visível e a entrada é controlada pelo solicitante. O alcance por outros dispositivos não foi verificado.
- **Severidade:** **Baixa** no contexto atual (probabilidade média × impacto baixo).
- **Como corrigir:** usar consulta parametrizada do conector MySQL, passando o termo de busca como dado separado da instrução SQL. Validar também tipo e tamanho do parâmetro, sem depender da validação como defesa contra injeção.

### 4. Busca expõe o campo de senha

- **Onde:** função `buscar`, linhas 41–46.
- **Descrição:** a rota não mostra controle de autenticação/autorização, consulta todas as colunas com `SELECT *` e serializa os resultados em JSON. Isso inclui a coluna `senha` definida na tabela.
- **Causa:** retorno de toda a linha do banco, inclusive um campo sensível, sem uma política de acesso visível.
- **Classificação:** CWE-200 (Exposure of Sensitive Information to an Unauthorized Actor) e CWE-862 (Missing Authorization); OWASP Top 10 2025: A01 Broken Access Control.
- **MITRE ATT&CK:** nenhuma técnica atribuída com confiança ao cenário local informado.
- **Impacto:** **Baixo** no laboratório atual, porque os dados são fictícios; o pilar afetado é a confidencialidade. Se a rota fosse usada com dados reais, poderia expor credenciais e outros dados de usuários.
- **Probabilidade:** **Média** para qualquer cliente que alcance a rota, pois não há verificação de autorização visível. A exposição de rede real não foi verificada.
- **Severidade:** **Baixa** no contexto atual (probabilidade média × impacto baixo).
- **Como corrigir:** exigir autorização apropriada para a operação e retornar apenas os campos necessários. Nunca incluir senhas — mesmo hashes — em respostas da API.

### 5. Exclusão sem autorização visível

- **Onde:** função `remover`, rota `DELETE /api/usuarios/<uid>`, linhas 54–60.
- **Descrição:** qualquer cliente que consiga chamar a rota pode solicitar a exclusão de um usuário pelo ID; não há verificação de identidade ou permissão no código mostrado.
- **Causa:** operação destrutiva disponível sem controle de autorização visível.
- **Classificação:** CWE-862 (Missing Authorization); OWASP Top 10 2025: A01 Broken Access Control.
- **MITRE ATT&CK:** nenhuma técnica atribuída com confiança ao cenário local informado.
- **Impacto:** **Baixo** no laboratório atual, pois os dados são fictícios; afeta integridade e disponibilidade dos registros. Com dados reais, a exclusão não autorizada poderia causar perda relevante.
- **Probabilidade:** **Média** para um cliente que alcance a rota, por não haver autorização visível. O alcance por outros dispositivos não foi verificado.
- **Severidade:** **Baixa** no contexto atual (probabilidade média × impacto baixo).
- **Como corrigir:** exigir autenticação e autorização por função antes de excluir; validar que a pessoa solicitante pode remover aquele registro; registrar a operação e, quando apropriado, preferir exclusão lógica ou um fluxo reversível.

### 6. XSS refletido no perfil

- **Onde:** função `perfil`, rota `GET /perfil`, linhas 49–51.
- **Descrição:** o parâmetro `u` é inserido diretamente no HTML retornado. Um valor controlado pelo solicitante pode ser interpretado pelo navegador como marcação ou script, em vez de texto.
- **Causa:** interpolação da entrada em HTML sem escape de saída.
- **Classificação:** CWE-79 (Cross-Site Scripting); OWASP Top 10 2025: A05 Injection.
- **MITRE ATT&CK:** não atribuo uma técnica com confiança para o cenário local e sem fluxo de usuários externos confirmado.
- **Impacto:** **Baixo** no cenário atual, sem dados reais ou sessão de usuário demonstrada; pode afetar integridade do conteúdo apresentado e, dependendo do contexto do navegador, confidencialidade de dados acessíveis na mesma origem.
- **Probabilidade:** **Baixa** no uso local declarado, pois depende de alguém abrir uma URL com entrada especialmente preparada. O alcance por outros dispositivos não foi verificado.
- **Severidade:** **Baixa** (probabilidade baixa × impacto baixo).
- **Como corrigir:** renderizar o valor com escape automático em um template HTML; não concatenar entrada não confiável em HTML. Se houver necessidade de permitir HTML, usar sanitização adequada a uma lista restrita de elementos e atributos.

### 7. Senhas armazenadas em texto puro

- **Onde:** definição da coluna `senha` em `preparar`, linhas 27–30, e registros de exemplo nas linhas 32–36.
- **Descrição:** os valores de senha são inseridos diretamente no banco, sem hash. A rota de busca também devolve esse campo (achado 4), aumentando a exposição.
- **Causa:** armazenamento e tratamento de senha como texto comum.
- **Classificação:** CWE-256 (Plaintext Storage of a Password); OWASP Top 10 2025: A04 Cryptographic Failures. A categoria A07 também discute armazenamento de senhas em texto puro como falha de autenticação.
- **MITRE ATT&CK:** nenhuma técnica atribuída com confiança ao cenário local informado.
- **Impacto:** **Baixo** no laboratório atual, pois as senhas são fictícias; o pilar afetado é a confidencialidade. Se senhas reais fossem armazenadas, um vazamento do banco as revelaria diretamente e poderia afetar outras contas caso fossem reutilizadas.
- **Probabilidade:** **Baixa** no contexto local e com dados fictícios; não foi feita avaliação de cópias, backups ou acesso ao banco.
- **Severidade:** **Baixa** (probabilidade baixa × impacto baixo).
- **Como corrigir:** não armazenar senhas recuperáveis. Usar uma função de hash de senha lenta, com sal individual, como Argon2id, scrypt ou bcrypt, e comparar verificando o hash durante a autenticação. Não reutilizar senhas de laboratório em outros serviços.

### 8. Constante com aparência de senha mestra no código

- **Onde:** linha 11, `SENHA_MESTRA`.
- **Descrição:** há uma string com aparência de senha diretamente no código. Ela não é usada em nenhuma outra parte do arquivo analisado, então não confirmei que seja uma credencial funcional.
- **Causa:** possível segredo mantido em código-fonte em vez de configuração segura.
- **Classificação:** CWE-798 (Use of Hard-coded Credentials); OWASP Top 10 2025: A07 Authentication Failures. Esta classificação é condicional: se for apenas um valor fictício sem uso, não é uma credencial ativa.
- **MITRE ATT&CK:** nenhuma técnica atribuída com confiança; não há uso da constante demonstrado no arquivo.
- **Impacto:** **Baixo** no estado observado, pois a constante não é consumida pelo código. Se for real ou reutilizada, sua divulgação pode comprometer sistemas que aceitem essa senha; o pilar afetado seria a confidencialidade e, conforme o uso, integridade/disponibilidade.
- **Probabilidade:** **Baixa** no contexto atual; depende de a string ser real, reutilizada ou utilizada por componentes não analisados.
- **Severidade:** **Baixa** (probabilidade baixa × impacto baixo no estado observado).
- **Como corrigir:** remover a constante se não for necessária. Se representar um segredo real, rotacioná-lo e carregá-lo de uma variável de ambiente ou cofre de segredos; nunca reutilizá-lo.

### 9. Rota de relatório sempre gera erro

- **Onde:** função `relatorio`, rota `GET /api/relatorio`, linhas 63–67.
- **Descrição:** a rota consulta `tabela_inexistente`, que não é criada por `preparar`. Portanto, a chamada tende a falhar com erro do banco e resposta HTTP 500.
- **Causa:** consulta a uma tabela inexistente e ausência de tratamento local do erro.
- **Classificação:** CWE-755 (Improper Handling of Exceptional Conditions); OWASP Top 10 2025: A10 Mishandling of Exceptional Conditions. Não classifico CWE-209 como achado confirmado: a exposição de detalhes depende da resposta real do servidor e do modo debug.
- **MITRE ATT&CK:** nenhuma técnica atribuída com confiança ao cenário local informado.
- **Impacto:** **Baixo**: a rota fica indisponível; a exposição de detalhes internos é possível com debug habilitado, mas não foi validada.
- **Probabilidade:** **Média** de ocorrer sempre que alguém chamar a rota; o impacto no restante da aplicação não foi avaliado.
- **Severidade:** **Baixa** no contexto atual (probabilidade média × impacto baixo).
- **Como corrigir:** consultar uma tabela existente e tratar falhas do banco de forma controlada. Retornar mensagem genérica ao cliente e manter detalhes técnicos apenas em logs protegidos; manter debug desativado em qualquer ambiente compartilhado.

## Boas práticas

1. Manter este laboratório isolado e usar somente dados fictícios; revisar o bind de rede e as regras de firewall antes de executá-lo.
2. Corrigir primeiro as configurações de debug/exposição e privilégios do banco; depois tratar autorização, exposição de credenciais e injeções.
3. Aplicar consultas parametrizadas, escape de saída HTML, autorização por operação e retorno explícito dos campos permitidos.
4. Usar uma conta de banco de menor privilégio e armazenamento seguro de senhas; manter qualquer segredo real fora do código e rotacioná-lo se já tiver sido versionado.
5. Depois de qualquer correção, repetir a revisão e adicionar testes de regressão para SQL injection, XSS, autorização e erros de banco. A análise aqui não validou correções.

## O que não foi verificado

- A acessibilidade real do serviço na rede local ou na internet, as regras de firewall e se o depurador pode ser alcançado. O código usa `0.0.0.0`, apesar do contexto de execução local informado.
- Os privilégios efetivos da conta MySQL `root`, o valor real da senha do banco e se `SENHA_MESTRA` é um segredo ativo ou fictício.
- Execução dinâmica, testes de exploração no laboratório, comportamento exato das respostas HTTP, versões do Flask/Werkzeug/MySQL Connector, dependências, logs, backups e controles externos ao arquivo `app.py`.
- Se existe autenticação ou middleware fora deste arquivo. Os achados de ausência de autorização se referem ao código de rota visível aqui.
- O efeito de `preparar()` sobre dados existentes: o código executa `DROP TABLE IF EXISTS usuarios` ao iniciar. Isso parece fazer parte da preparação do laboratório, mas apagaria dados dessa tabela se o banco deixasse de ser descartável.

Não foram atribuídos CVEs nem notas CVSS. As categorias OWASP foram conferidas na lista oficial OWASP Top 10:2025: https://top10.owasp.org/2025/. Nenhuma técnica MITRE ATT&CK foi tratada como aplicável ao cenário local sem confirmação de exposição; T1190 é condicional a uma aplicação publicamente exposta.


# Relatório técnico — Análise e correção de SQL Injection

## 1. Objetivo

Este exercício teve como objetivo compreender uma vulnerabilidade de SQL Injection em uma aplicação Python desenvolvida para um laboratório educacional.

A atividade envolveu a identificação do problema, a compreensão dos riscos, a aplicação de uma correção e uma nova análise do código.

## 2. Ambiente utilizado

- Sistema operacional: Linux Ubuntu.
- Linguagem: Python.
- Banco de dados: SQLite.
- Aplicação: `agent/app.py`.
- Agente de apoio: DIO Agent.
- Harness: Hermes.
- Tipo de análise: estática.

A atividade foi realizada em uma aplicação local, utilizando dados fictícios.

## 3. Identificação do problema

Na versão inicial da aplicação, os valores informados pelo usuário eram incorporados diretamente à consulta SQL por meio de concatenação de strings.

Exemplo simplificado do código original:

```python
consulta = (
    "SELECT * FROM usuarios "
    f"WHERE usuario = '{usuario}' "
    f"AND senha = '{senha}'"
)

cursor.execute(consulta)
```

O problema dessa abordagem é que os dados recebidos são incorporados diretamente à estrutura da consulta.

Isso pode permitir que uma entrada seja interpretada como parte do comando SQL, em vez de ser tratada apenas como um valor.

**Vulnerabilidade identificada:** SQL Injection.

**Classificação:** CWE-89 — Improper Neutralization of Special Elements used in an SQL Command.

## 4. Impacto potencial

Dependendo do contexto e das permissões disponíveis para a aplicação, uma falha desse tipo pode comprometer:

- Confidencialidade das informações armazenadas.
- Integridade dos registros do banco de dados.
- Disponibilidade dos dados e da aplicação.

O impacto efetivo depende da estrutura do banco, das permissões e de como a aplicação utiliza as consultas.

## 5. Correção implementada

A correção consistiu em substituir a concatenação de strings por uma consulta parametrizada.

Código corrigido:

```python
cursor.execute(
    "SELECT * FROM usuarios WHERE usuario = ? AND senha = ?",
    (usuario, senha)
)
```

Nesse formato, os valores são enviados separadamente da instrução SQL.

O SQLite trata os parâmetros como dados, evitando que sejam interpretados como parte da estrutura da consulta.

Essa abordagem reduz o risco de SQL Injection nesse ponto da aplicação.

## 6. Nova análise com o Hermes

Após a alteração, o código foi submetido novamente à análise do DIO Agent utilizando o Hermes.

O resultado reconheceu que a consulta parametrizada estava implementada corretamente e que não havia evidência de SQL Injection no trecho analisado.

Entretanto, a análise identificou outros pontos que mereciam atenção:

### 6.1 Armazenamento de senhas em texto puro

As senhas estavam armazenadas diretamente no código ou na estrutura de dados utilizada pelo laboratório.

**Recomendação:** utilizar algoritmos apropriados para armazenamento de senhas, como Argon2id, bcrypt ou scrypt.

### 6.2 Credenciais definidas diretamente no código

Foram identificadas credenciais de exemplo definidas diretamente na aplicação.

**Recomendação:** evitar credenciais padrão e remover informações sensíveis do código-fonte.

### 6.3 Entrada de senha visível

A aplicação utilizava `input()` para receber a senha, permitindo que o texto digitado aparecesse no terminal.

**Recomendação:** considerar a utilização de `getpass.getpass()` para ocultar a entrada da senha no terminal.

## 7. Resultado da análise

| Item analisado | Resultado |
|---|---|
| Consulta SQL com concatenação | Identificada na versão inicial |
| Utilização de parâmetros SQL | Correção implementada |
| SQL Injection no trecho corrigido | Não identificada na análise estática |
| Senhas em texto puro | Ponto de atenção identificado |
| Credenciais no código | Ponto de atenção identificado |
| Exibição da senha no terminal | Ponto de atenção identificado |

## 8. Limitações

A análise realizada pelo Hermes foi estática, baseada na leitura do código-fonte.

Não foram considerados testes dinâmicos ou uma auditoria completa da aplicação.

Portanto, a ausência de SQL Injection no trecho corrigido não representa uma certificação de segurança de toda a aplicação.

## 9. Aprendizado

O principal aprendizado foi compreender que corrigir uma vulnerabilidade não significa necessariamente que toda a aplicação esteja segura.

A análise também permitiu perceber a importância de avaliar o código de maneira mais ampla, considerando armazenamento de credenciais, tratamento de entradas e outras práticas de desenvolvimento seguro.

A utilização de consultas parametrizadas é uma medida simples e importante para evitar SQL Injection, mas precisa fazer parte de um conjunto maior de boas práticas de segurança.

# Relatório técnico — Análise e correção de SQL Injection

## 1. Objetivo

Este exercício teve como objetivo compreender uma vulnerabilidade de SQL Injection em uma aplicação Python desenvolvida para um laboratório educacional.

A atividade envolveu a identificação do problema, a compreensão dos riscos, a aplicação de uma correção e uma nova análise do código.

## 2. Ambiente utilizado

- Sistema operacional: Linux Ubuntu.
- Linguagem: Python.
- Banco de dados: SQLite.
- Aplicação: `agent/app.py`.
- Agente de apoio: DIO Agent.
- Harness: Hermes.
- Tipo de análise: estática.

A atividade foi realizada em uma aplicação local, utilizando dados fictícios.

## 3. Identificação do problema

Na versão inicial da aplicação, os valores informados pelo usuário eram incorporados diretamente à consulta SQL por meio de concatenação de strings.

Exemplo simplificado do código original:

```python
consulta = (
    "SELECT * FROM usuarios "
    f"WHERE usuario = '{usuario}' "
    f"AND senha = '{senha}'"
)

cursor.execute(consulta)
```

O problema dessa abordagem é que os dados recebidos são incorporados diretamente à estrutura da consulta.

Isso pode permitir que uma entrada seja interpretada como parte do comando SQL, em vez de ser tratada apenas como um valor.

**Vulnerabilidade identificada:** SQL Injection.

**Classificação:** CWE-89 — Improper Neutralization of Special Elements used in an SQL Command.

## 4. Impacto potencial

Dependendo do contexto e das permissões disponíveis para a aplicação, uma falha desse tipo pode comprometer:

- Confidencialidade das informações armazenadas.
- Integridade dos registros do banco de dados.
- Disponibilidade dos dados e da aplicação.

O impacto efetivo depende da estrutura do banco, das permissões e de como a aplicação utiliza as consultas.

## 5. Correção implementada

A correção consistiu em substituir a concatenação de strings por uma consulta parametrizada.

Código corrigido:

```python
cursor.execute(
    "SELECT * FROM usuarios WHERE usuario = ? AND senha = ?",
    (usuario, senha)
)
```

Nesse formato, os valores são enviados separadamente da instrução SQL.

O SQLite trata os parâmetros como dados, evitando que sejam interpretados como parte da estrutura da consulta.

Essa abordagem reduz o risco de SQL Injection nesse ponto da aplicação.

## 6. Nova análise com o Hermes

Após a alteração, o código foi submetido novamente à análise do DIO Agent utilizando o Hermes.

O resultado reconheceu que a consulta parametrizada estava implementada corretamente e que não havia evidência de SQL Injection no trecho analisado.

Entretanto, a análise identificou outros pontos que mereciam atenção:

### 6.1 Armazenamento de senhas em texto puro

As senhas estavam armazenadas diretamente no código ou na estrutura de dados utilizada pelo laboratório.

**Recomendação:** utilizar algoritmos apropriados para armazenamento de senhas, como Argon2id, bcrypt ou scrypt.

### 6.2 Credenciais definidas diretamente no código

Foram identificadas credenciais de exemplo definidas diretamente na aplicação.

**Recomendação:** evitar credenciais padrão e remover informações sensíveis do código-fonte.

### 6.3 Entrada de senha visível

A aplicação utilizava `input()` para receber a senha, permitindo que o texto digitado aparecesse no terminal.

**Recomendação:** considerar a utilização de `getpass.getpass()` para ocultar a entrada da senha no terminal.

## 7. Resultado da análise

| Item analisado | Resultado |
|---|---|
| Consulta SQL com concatenação | Identificada na versão inicial |
| Utilização de parâmetros SQL | Correção implementada |
| SQL Injection no trecho corrigido | Não identificada na análise estática |
| Senhas em texto puro | Ponto de atenção identificado |
| Credenciais no código | Ponto de atenção identificado |
| Exibição da senha no terminal | Ponto de atenção identificado |

## 8. Limitações

A análise realizada pelo Hermes foi estática, baseada na leitura do código-fonte.

Não foram considerados testes dinâmicos ou uma auditoria completa da aplicação.

Portanto, a ausência de SQL Injection no trecho corrigido não representa uma certificação de segurança de toda a aplicação.

## 9. Aprendizado

O principal aprendizado foi compreender que corrigir uma vulnerabilidade não significa necessariamente que toda a aplicação esteja segura.

A análise também permitiu perceber a importância de avaliar o código de maneira mais ampla, considerando armazenamento de credenciais, tratamento de entradas e outras práticas de desenvolvimento seguro.

A utilização de consultas parametrizadas é uma medida simples e importante para evitar SQL Injection, mas precisa fazer parte de um conjunto maior de boas práticas de segurança.

# Relatório técnico — Análise e correção de SQL Injection

## 1. Objetivo

Este exercício teve como objetivo compreender uma vulnerabilidade de SQL Injection em uma aplicação Python desenvolvida para um laboratório educacional.

A atividade envolveu a identificação do problema, a compreensão dos riscos, a aplicação de uma correção e uma nova análise do código.

## 2. Ambiente utilizado

- Sistema operacional: Linux Ubuntu.
- Linguagem: Python.
- Banco de dados: SQLite.
- Aplicação: `agent/app.py`.
- Agente de apoio: DIO Agent.
- Harness: Hermes.
- Tipo de análise: estática.

A atividade foi realizada em uma aplicação local, utilizando dados fictícios.

## 3. Identificação do problema

Na versão inicial da aplicação, os valores informados pelo usuário eram incorporados diretamente à consulta SQL por meio de concatenação de strings.

Exemplo simplificado do código original:

```python
consulta = (
    "SELECT * FROM usuarios "
    f"WHERE usuario = '{usuario}' "
    f"AND senha = '{senha}'"
)

cursor.execute(consulta)
```

O problema dessa abordagem é que os dados recebidos são incorporados diretamente à estrutura da consulta.

Isso pode permitir que uma entrada seja interpretada como parte do comando SQL, em vez de ser tratada apenas como um valor.

**Vulnerabilidade identificada:** SQL Injection.

**Classificação:** CWE-89 — Improper Neutralization of Special Elements used in an SQL Command.

## 4. Impacto potencial

Dependendo do contexto e das permissões disponíveis para a aplicação, uma falha desse tipo pode comprometer:

- Confidencialidade das informações armazenadas.
- Integridade dos registros do banco de dados.
- Disponibilidade dos dados e da aplicação.

O impacto efetivo depende da estrutura do banco, das permissões e de como a aplicação utiliza as consultas.

## 5. Correção implementada

A correção consistiu em substituir a concatenação de strings por uma consulta parametrizada.

Código corrigido:

```python
cursor.execute(
    "SELECT * FROM usuarios WHERE usuario = ? AND senha = ?",
    (usuario, senha)
)
```

Nesse formato, os valores são enviados separadamente da instrução SQL.

O SQLite trata os parâmetros como dados, evitando que sejam interpretados como parte da estrutura da consulta.

Essa abordagem reduz o risco de SQL Injection nesse ponto da aplicação.

## 6. Nova análise com o Hermes

Após a alteração, o código foi submetido novamente à análise do DIO Agent utilizando o Hermes.

O resultado reconheceu que a consulta parametrizada estava implementada corretamente e que não havia evidência de SQL Injection no trecho analisado.

Entretanto, a análise identificou outros pontos que mereciam atenção:

### 6.1 Armazenamento de senhas em texto puro

As senhas estavam armazenadas diretamente no código ou na estrutura de dados utilizada pelo laboratório.

**Recomendação:** utilizar algoritmos apropriados para armazenamento de senhas, como Argon2id, bcrypt ou scrypt.

### 6.2 Credenciais definidas diretamente no código

Foram identificadas credenciais de exemplo definidas diretamente na aplicação.

**Recomendação:** evitar credenciais padrão e remover informações sensíveis do código-fonte.

### 6.3 Entrada de senha visível

A aplicação utilizava `input()` para receber a senha, permitindo que o texto digitado aparecesse no terminal.

**Recomendação:** considerar a utilização de `getpass.getpass()` para ocultar a entrada da senha no terminal.

## 7. Resultado da análise

| Item analisado | Resultado |
|---|---|
| Consulta SQL com concatenação | Identificada na versão inicial |
| Utilização de parâmetros SQL | Correção implementada |
| SQL Injection no trecho corrigido | Não identificada na análise estática |
| Senhas em texto puro | Ponto de atenção identificado |
| Credenciais no código | Ponto de atenção identificado |
| Exibição da senha no terminal | Ponto de atenção identificado |

## 8. Limitações

A análise realizada pelo Hermes foi estática, baseada na leitura do código-fonte.

Não foram considerados testes dinâmicos ou uma auditoria completa da aplicação.

Portanto, a ausência de SQL Injection no trecho corrigido não representa uma certificação de segurança de toda a aplicação.

## 9. Aprendizado

O principal aprendizado foi compreender que corrigir uma vulnerabilidade não significa necessariamente que toda a aplicação esteja segura.

A análise também permitiu perceber a importância de avaliar o código de maneira mais ampla, considerando armazenamento de credenciais, tratamento de entradas e outras práticas de desenvolvimento seguro.

A utilização de consultas parametrizadas é uma medida simples e importante para evitar SQL Injection, mas precisa fazer parte de um conjunto maior de boas práticas de segurança.

# Relatório técnico — Análise e correção de SQL Injection

## 1. Objetivo

Este exercício teve como objetivo compreender uma vulnerabilidade de SQL Injection em uma aplicação Python desenvolvida para um laboratório educacional.

A atividade envolveu a identificação do problema, a compreensão dos riscos, a aplicação de uma correção e uma nova análise do código.

## 2. Ambiente utilizado

- Sistema operacional: Linux Ubuntu.
- Linguagem: Python.
- Banco de dados: SQLite.
- Aplicação: `agent/app.py`.
- Agente de apoio: DIO Agent.
- Harness: Hermes.
- Tipo de análise: estática.

A atividade foi realizada em uma aplicação local, utilizando dados fictícios.

## 3. Identificação do problema

Na versão inicial da aplicação, os valores informados pelo usuário eram incorporados diretamente à consulta SQL por meio de concatenação de strings.

Exemplo simplificado do código original:

```python
consulta = (
    "SELECT * FROM usuarios "
    f"WHERE usuario = '{usuario}' "
    f"AND senha = '{senha}'"
)

cursor.execute(consulta)
```

O problema dessa abordagem é que os dados recebidos são incorporados diretamente à estrutura da consulta.

Isso pode permitir que uma entrada seja interpretada como parte do comando SQL, em vez de ser tratada apenas como um valor.

**Vulnerabilidade identificada:** SQL Injection.

**Classificação:** CWE-89 — Improper Neutralization of Special Elements used in an SQL Command.

## 4. Impacto potencial

Dependendo do contexto e das permissões disponíveis para a aplicação, uma falha desse tipo pode comprometer:

- Confidencialidade das informações armazenadas.
- Integridade dos registros do banco de dados.
- Disponibilidade dos dados e da aplicação.

O impacto efetivo depende da estrutura do banco, das permissões e de como a aplicação utiliza as consultas.

## 5. Correção implementada

A correção consistiu em substituir a concatenação de strings por uma consulta parametrizada.

Código corrigido:

```python
cursor.execute(
    "SELECT * FROM usuarios WHERE usuario = ? AND senha = ?",
    (usuario, senha)
)
```

Nesse formato, os valores são enviados separadamente da instrução SQL.

O SQLite trata os parâmetros como dados, evitando que sejam interpretados como parte da estrutura da consulta.

Essa abordagem reduz o risco de SQL Injection nesse ponto da aplicação.

## 6. Nova análise com o Hermes

Após a alteração, o código foi submetido novamente à análise do DIO Agent utilizando o Hermes.

O resultado reconheceu que a consulta parametrizada estava implementada corretamente e que não havia evidência de SQL Injection no trecho analisado.

Entretanto, a análise identificou outros pontos que mereciam atenção:

### 6.1 Armazenamento de senhas em texto puro

As senhas estavam armazenadas diretamente no código ou na estrutura de dados utilizada pelo laboratório.

**Recomendação:** utilizar algoritmos apropriados para armazenamento de senhas, como Argon2id, bcrypt ou scrypt.

### 6.2 Credenciais definidas diretamente no código

Foram identificadas credenciais de exemplo definidas diretamente na aplicação.

**Recomendação:** evitar credenciais padrão e remover informações sensíveis do código-fonte.

### 6.3 Entrada de senha visível

A aplicação utilizava `input()` para receber a senha, permitindo que o texto digitado aparecesse no terminal.

**Recomendação:** considerar a utilização de `getpass.getpass()` para ocultar a entrada da senha no terminal.

## 7. Resultado da análise

| Item analisado | Resultado |
|---|---|
| Consulta SQL com concatenação | Identificada na versão inicial |
| Utilização de parâmetros SQL | Correção implementada |
| SQL Injection no trecho corrigido | Não identificada na análise estática |
| Senhas em texto puro | Ponto de atenção identificado |
| Credenciais no código | Ponto de atenção identificado |
| Exibição da senha no terminal | Ponto de atenção identificado |

## 8. Limitações

A análise realizada pelo Hermes foi estática, baseada na leitura do código-fonte.

Não foram considerados testes dinâmicos ou uma auditoria completa da aplicação.

Portanto, a ausência de SQL Injection no trecho corrigido não representa uma certificação de segurança de toda a aplicação.

## 9. Aprendizado

O principal aprendizado foi compreender que corrigir uma vulnerabilidade não significa necessariamente que toda a aplicação esteja segura.

A análise também permitiu perceber a importância de avaliar o código de maneira mais ampla, considerando armazenamento de credenciais, tratamento de entradas e outras práticas de desenvolvimento seguro.

A utilização de consultas parametrizadas é uma medida simples e importante para evitar SQL Injection, mas precisa fazer parte de um conjunto maior de boas práticas de segurança.

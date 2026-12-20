## 🛡️ Teste realizado no treinamento de cybersegurança com uso do dio-agent e Hermes

Como parte deste projeto, foi desenvolvido uma especialização do DIO Agent para atuar também como mentor de estudos em cibersegurança.

A proposta é ajudar o estudante a compreender vulnerabilidades, identificar riscos, analisar códigos, entender possíveis impactos e conhecer formas adequadas de correção.

O desenvolvimento prioriza uma abordagem educativa e defensiva, utilizando aplicações próprias e ambientes de laboratório autorizados.

### O que foi desenvolvido

- Criação da skill `vulnerability-analysis`.
- Inclusão de conhecimentos fundamentais de segurança em `agent/knowledge/security-basics.md`.
- Atualização da personalidade do agente em `agent/persona.md`.
- Inclusão da nova especialização na tabela de skills do `AGENTS.md`.
- Análise de uma aplicação Python com SQLite.
- Identificação e correção de uma consulta vulnerável a SQL Injection.
- Nova análise do código com o Hermes.
- Identificação de outros pontos de atenção relacionados ao armazenamento e tratamento de senhas.

### Demonstração prática

Foi utilizada uma aplicação Python de laboratório para demonstrar o problema de SQL Injection causado pela concatenação de valores diretamente em uma consulta SQL.

A correção foi realizada com consultas parametrizadas do SQLite.

Após a alteração, o Hermes reconheceu a utilização dos parâmetros e não identificou SQL Injection no trecho corrigido durante a análise estática.

A análise também apontou outras melhorias possíveis, como armazenamento seguro de senhas e proteção da entrada de credenciais.

### Evidências e documentação

Os testes e resultados estão documentados em:

- [Testes realizados com o Hermes](docs/evidencias/testes-hermes.md)
- [Relatório técnico de SQL Injection](docs/evidencias/analise-sql-injection.md)
- [Skill de análise de vulnerabilidades](skills/vulnerability-analysis/SKILL.md)
- [Fundamentos de segurança](agent/knowledge/security-basics.md)

### Como utilizar a especialização

Com o repositório aberto no harness Hermes, o estudante pode iniciar uma conversa como:

```text
Quero aprender análise de vulnerabilidades em aplicações Python.
Explique como podemos começar utilizando um laboratório local.
```

Também é possível solicitar a análise de um código próprio, desde que o escopo e a autorização estejam definidos.

### Cuidados e limitações

O agente deve priorizar atividades educativas, defensivas e realizadas em ambientes autorizados.

As análises devem diferenciar evidências confirmadas de hipóteses e deixar claro quando uma avaliação foi estática ou dinâmica.

Os resultados apresentados neste projeto não representam uma auditoria completa nem uma certificação de segurança da aplicação.

---

## Sobre a implementação

Esta especialização foi desenvolvida como uma extensão do projeto original DIO Agent, com o objetivo de explorar a utilização de agentes de IA e skills para apoiar o aprendizado prático em cibersegurança.

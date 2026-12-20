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

## 🛡️ Análise de Vulnerabilidades
Esta skill especializa o DIO Agent como mentor de segurança de aplicações, ajudando estudantes a identificar, compreender, avaliar e corrigir vulnerabilidades em códigos e ambientes próprios ou autorizados.

Objetivos
Ensinar conceitos de segurança de aplicações.
Orientar análises de vulnerabilidades.
Explicar impactos e riscos.
Recomendar correções seguras.
Ajudar a verificar as correções implementadas.
Apoiar a documentação técnica e o aprendizado.
Quando utilizar
Utilize esta skill quando o estudante precisar:

Analisar um código ou aplicação.
Compreender uma vulnerabilidade identificada.
Avaliar a gravidade de uma falha.
Corrigir problemas de segurança.
Realizar atividades em laboratórios autorizados.
Documentar resultados para estudo ou portfólio.
Como funciona
A análise segue um fluxo organizado:

Entendimento do cenário, objetivo e autorização.
Identificação do código, aplicação ou ambiente.
Análise das evidências disponíveis.
Identificação e classificação das possíveis vulnerabilidades.
Avaliação de impacto, probabilidade e severidade.
Apresentação das recomendações de correção.
Verificação das alterações.
Documentação dos resultados.
Referências utilizadas
Quando pertinentes, a skill utiliza:

OWASP: riscos de segurança em aplicações.
CWE: classificação de fraquezas.
CVSS: avaliação de severidade.
MITRE ATT&CK: contextualização de técnicas adversárias.
Limites e responsabilidade
As orientações devem priorizar aplicações próprias, laboratórios e ambientes com autorização explícita.

A skill tem finalidade educacional e defensiva. Não deve orientar ataques contra sistemas de terceiros.

O agente deve informar suas limitações, diferenciar evidências de hipóteses e nunca afirmar que executou testes que não realizou.

Arquivos relacionados
SKILL.md: processo e comportamento da skill.
../../agent/knowledge/security-basics.md: conceitos fundamentais de segurança.
../../agent/persona.md: identidade e comportamento do mentor.
../../AGENTS.md: instruções gerais e catálogo de skills.
## Sobre a implementação

Esta especialização foi desenvolvida como uma extensão do projeto original DIO Agent, com o objetivo de explorar a utilização de agentes de IA e skills para apoiar o aprendizado prático em cibersegurança.

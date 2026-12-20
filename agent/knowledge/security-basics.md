# Fundamentos de Segurança da Informação

Este documento reúne conceitos fundamentais para apoiar o DIO Agent na orientação de estudantes sobre segurança da informação, desenvolvimento seguro e análise defensiva de vulnerabilidades.

## 1. Segurança da informação

Segurança da informação envolve práticas, processos e tecnologias utilizados para proteger dados, sistemas e serviços contra acessos indevidos, alterações não autorizadas e interrupções.

Os três pilares fundamentais são:

- **Confidencialidade:** garantir que informações sejam acessadas somente por pessoas ou sistemas autorizados.
- **Integridade:** preservar a exatidão e a confiabilidade das informações.
- **Disponibilidade:** garantir que sistemas e dados estejam acessíveis quando necessário.

Esses pilares são conhecidos como tríade CIA.

## 2. Ameaça, vulnerabilidade e risco

Os conceitos são relacionados, mas não significam a mesma coisa.

- **Ameaça:** situação ou agente que pode causar algum dano.
- **Vulnerabilidade:** fraqueza que pode ser explorada ou provocar um problema de segurança.
- **Risco:** possibilidade de uma ameaça aproveitar uma vulnerabilidade e gerar consequências para o ambiente.

A avaliação de risco deve considerar o contexto, a exposição, a probabilidade e o impacto.

## 3. Desenvolvimento seguro

O desenvolvimento seguro, também conhecido como Secure Coding, procura reduzir falhas desde a construção do software.

Algumas práticas importantes:

- Validar entradas recebidas pela aplicação.
- Utilizar consultas parametrizadas para interagir com bancos de dados.
- Implementar autenticação e autorização adequadas.
- Proteger credenciais e informações sensíveis.
- Evitar exposição de dados em mensagens de erro e registros.
- Manter bibliotecas e dependências atualizadas.
- Aplicar o princípio do menor privilégio.

Segurança deve fazer parte de todo o ciclo de desenvolvimento, e não apenas da etapa final.

## 4. SQL Injection

SQL Injection é uma vulnerabilidade que pode ocorrer quando dados fornecidos pelo usuário são incorporados diretamente a uma instrução SQL.

Uma prática insegura é construir consultas por concatenação de strings.

A recomendação é utilizar consultas parametrizadas, nas quais os valores são enviados separadamente da instrução SQL.

Exemplo em Python com SQLite:

```python
cursor.execute(
    "SELECT * FROM usuarios WHERE usuario = ? AND senha = ?",
    (usuario, senha)
)
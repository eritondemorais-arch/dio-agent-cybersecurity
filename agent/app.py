
import sqlite3


# Conecta ao banco de dados local.
# Caso não exista, o SQLite criará o arquivo.
conexao = sqlite3.connect("laboratorio.db")

cursor = conexao.cursor()


# Cria a tabela de usuários.
cursor.execute("""
CREATE TABLE IF NOT EXISTS usuarios (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    usuario TEXT NOT NULL,
    senha TEXT NOT NULL
)
""")

# Insere um usuário fictício para o laboratório.
cursor.execute("""
INSERT OR IGNORE INTO usuarios (id, usuario, senha)
VALUES (1, 'aluno', 'senha123')
""")

conexao.commit()

def autenticar(usuario, senha):

    # Consulta parametrizada:
    # Os valores são enviados separadamente ao SQLite.
    cursor.execute(
        "SELECT * FROM usuarios WHERE usuario = ? AND senha = ?",
        (usuario, senha)
    )

    # Recupera o resultado da consulta.
    resultado = cursor.fetchone()

    # Verifica se o usuário foi encontrado.
    if resultado:
        print("Login realizado com sucesso!")
    else:
        print("Usuário ou senha inválidos.")

# Entrada de dados pelo terminal.
usuario = input("Usuário: ")
senha = input("Senha: ")

autenticar(usuario, senha)

conexao.close()

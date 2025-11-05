import sqlite3

con = sqlite3.connect("banco.db") # Cria a conexão com o banco de dados. Se o banco não existir, ele cria

cursor = con.cursor() # Cria o objeto cursor, que executa os comandos SQL

cursor.execute("CREATE TABLE Livros (id INTEGER PRIMARY KEY AUTOINCREMENT, titulo TEXT NOT NULL UNIQUE, " \
"autor TEXT, ano INTEGER, genero TEXT, disponivel INTEGER)") # Criando tabela Livros
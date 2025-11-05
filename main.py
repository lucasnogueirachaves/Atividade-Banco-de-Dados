import sqlite3

con = sqlite3.connect("banco.db") # Cria a conexão com o banco de dados. Se o banco não existir, ele cria

cursor = con.cursor() # Cria o objeto cursor, que executa os comandos SQL

# Criando tabela Livros
'''
cursor.execute("CREATE TABLE Livros (id INTEGER PRIMARY KEY AUTOINCREMENT, titulo TEXT NOT NULL UNIQUE, " \
"autor TEXT, ano INTEGER, genero TEXT, disponivel INTEGER)") 

'''
# Inserindo 5 livros
'''
cursor.execute("INSERT INTO Livros VALUES (0, '1984', 'George Orwell', 1949, 'Distopia', 1)," \
    "(1, 'Dom Casmurro', 'Machado de Assis', 1899, 'Romance psicológico', 0)," \
    "(2, 'O Senhor dos Anéis: A Sociedade do Anel', 'J. R. R. Tolkien', 1954, 'Fantasia épica', 1)," \
    "(3, 'Orgulho e Preconceito', 'Jane Austen', 1813, 'romance', 0)," \
    "(4, 'O Código Da Vinci', 'Dan Brown', 2003, 'Suspense', 1)")

con.commit()

'''

# Consultando livros disponíveis
'''
cursor.execute("SELECT * FROM Livros WHERE disponivel = 1")
dados = cursor.fetchall()

for linha in dados:
    print(linha)

'''
# Alterando a disponibilidade
'''
cursor.execute("UPDATE Livros SET disponivel = ? WHERE id = ?", (1, 1))

con.commit()

'''

# Listando em em ordem decrescente por ano
'''
cursor.execute('''
    #SELECT * FROM Livros
    #ORDER BY ano DESC;
''')

dados = cursor.fetchall()

for linha in dados:
    print(linha)

'''
# Deleta livros com ano anterior a 1940
'''
cursor.execute('''
    #DELETE FROM Livros
    #WHERE ano < 1940;
''')

con.commit()

'''

# Criando tabela Usuario
'''
cursor.execute('''
#    CREATE TABLE Usuario
#    (id INTEGER PRIMARY KEY AUTOINCREMENT,
#    nome TEXT)
''')

'''

# Adicionando coluna idade
'''
cursor.execute('''
#    ALTER TABLE Usuario
#    ADD COLUMN idade INTEGER;
''')

'''
# Adicionando 5 novos usuários usando executemany()
'''
usuarios = [
    (0, 'Lucas', 19),
    (1, 'Maria', 20),
    (2, 'Lucia', 51),
    (3, 'Carlos', 60),
    (4, 'Manoel', 21)
]

cursor.executemany('''
#    INSERT INTO Usuario VALUES (?, ?, ?)
''', usuarios)

con.commit()

'''

# Deletando tabela Usuario

cursor.execute("DROP TABLE IF EXISTS Usuario")

con.commit()
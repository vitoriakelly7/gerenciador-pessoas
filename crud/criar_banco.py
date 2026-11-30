import sqlite3

NOME_BANCO = 'cadastro.db'

def criar_banco():
    try:
        with sqlite3.connect(NOME_BANCO) as db:
            cur = db.cursor()
            cur.execute("CREATE TABLE IF NOT EXISTS pessoas (cod INTEDER PRIMARY KEY
            AUTOINCREMENT, nome TEXT NOT NULL, altura REAL NOT NULL);")
            return True

    except sqlite3.Error as erro:
        print(f'Falha na criação do banco: {erro}')
        return False     


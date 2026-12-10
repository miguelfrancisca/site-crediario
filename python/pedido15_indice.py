# Pedido 15 em Python: medir a diferença de velocidade de um índice.
# Cria um banco separado (teste_indice.db) com 1 milhão de vendas de mentira.
import random
import sqlite3
import time

banco = sqlite3.connect("teste_indice.db")
banco.execute("DROP TABLE IF EXISTS vendas")
banco.execute("CREATE TABLE vendas (id INTEGER, cliente_id INTEGER, valor INTEGER)")

# 1 milhão de vendas, com clientes de 1 a 100 mil
linhas = [(i, random.randint(1, 100000), random.randint(10, 500)) for i in range(1, 1000001)]
banco.executemany("INSERT INTO vendas VALUES (?, ?, ?)", linhas)
banco.commit()

# SEM índice: o banco lê o milhão de linhas (SCAN)
inicio = time.time()
banco.execute("SELECT * FROM vendas WHERE cliente_id = 42").fetchall()
print("Sem índice:", time.time() - inicio, "segundos")

banco.execute("CREATE INDEX idx_vendas_cliente ON vendas(cliente_id)")

# COM índice: o banco vai direto às linhas do cliente 42 (SEARCH)
inicio = time.time()
banco.execute("SELECT * FROM vendas WHERE cliente_id = 42").fetchall()
print("Com índice:", time.time() - inicio, "segundos")
banco.close()

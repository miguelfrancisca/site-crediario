# Quantos clientes há em cada cidade, lendo direto do banco SQLite.
# Rodar dentro da pasta crediario, onde fica o crediario.db.
import pandas as pd
import sqlite3

banco = sqlite3.connect("crediario.db")

clientes = pd.read_sql("SELECT * FROM clientes", banco)

resultado = clientes.groupby("cidade").size()

print(resultado)

banco.close()

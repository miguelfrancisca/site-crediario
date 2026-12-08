# Pedido 12 em Python: o mesmo que ROW_NUMBER() OVER (ORDER BY limite DESC, nome).
# Rodar dentro da pasta crediario, onde fica o crediario.db.
import pandas as pd
import sqlite3

banco = sqlite3.connect("crediario.db")
clientes = pd.read_sql("SELECT nome, limite FROM clientes", banco)
banco.close()

clientes = clientes.sort_values(["limite", "nome"], ascending=[False, True])  # ORDER BY limite DESC, nome
clientes["numero"] = range(1, len(clientes) + 1)                              # ROW_NUMBER()
print(clientes)

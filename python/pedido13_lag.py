# Pedido 13 em Python: o mesmo que LAG(valor) OVER (ORDER BY id).
# Rodar dentro da pasta crediario, onde fica o crediario.db.
import pandas as pd
import sqlite3

banco = sqlite3.connect("crediario.db")
parcelas = pd.read_sql("SELECT id, valor FROM parcelas", banco)
banco.close()

parcelas = parcelas.sort_values("id")                       # ORDER BY id
parcelas["valor_anterior"] = parcelas["valor"].shift(1)     # LAG(valor); a primeira fica NaN (o NULL do Pandas)
print(parcelas)

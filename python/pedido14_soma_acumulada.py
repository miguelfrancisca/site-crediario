# Pedido 14 em Python: o mesmo que SUM(valor) OVER (ORDER BY id).
# Rodar dentro da pasta crediario, onde fica o crediario.db.
import pandas as pd
import sqlite3

banco = sqlite3.connect("crediario.db")
parcelas = pd.read_sql("SELECT id, valor FROM parcelas", banco)
banco.close()

parcelas = parcelas.sort_values("id")                  # ORDER BY id (no Python, a ordem vem antes)
parcelas["acumulado"] = parcelas["valor"].cumsum()     # SUM(valor) OVER (...): soma acumulada
print(parcelas)

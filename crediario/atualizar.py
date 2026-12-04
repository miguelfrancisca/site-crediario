# Copia as tabelas do Supabase para o arquivo crediario.db (SQLite).
import json, sqlite3, urllib.request
from pathlib import Path

URL = "https://sygddrsotwggfpayrdlo.supabase.co/rest/v1/"
CHAVE = "sb_publishable_ypS1gDG8kOkHzxxPtzCB1g_kwsfyzhR"  # chave pública, só leitura
TABELAS = {
    "clientes": ["id", "nome", "cidade", "limite"],
    "parcelas": ["id", "cliente_id", "numero", "valor", "status"],
}

# Baixa tudo antes de mexer no arquivo: se a internet falhar, nada se perde.
dados = {}
for tabela in TABELAS:
    with urllib.request.urlopen(f"{URL}{tabela}?select=*&order=id&apikey={CHAVE}", timeout=30) as r:
        dados[tabela] = json.load(r)

banco = sqlite3.connect(Path(__file__).with_name("crediario.db"))
banco.execute("""CREATE TABLE IF NOT EXISTS clientes (
  id INTEGER PRIMARY KEY, nome TEXT, cidade TEXT, limite INTEGER)""")
banco.execute("""CREATE TABLE IF NOT EXISTS parcelas (
  id INTEGER PRIMARY KEY, cliente_id INTEGER REFERENCES clientes(id),
  numero INTEGER, valor INTEGER, status TEXT)""")
with banco:
    for tabela, colunas in TABELAS.items():
        banco.execute(f"DELETE FROM {tabela}")
        banco.executemany(
            f"INSERT INTO {tabela} VALUES ({','.join('?' * len(colunas))})",
            [[linha[c] for c in colunas] for linha in dados[tabela]])
        print(f"{tabela}: {len(dados[tabela])} linhas copiadas")
# As mesmas contas do painel do Power BI. São consultas salvas: recalculam sozinhas.
banco.executescript("""
DROP VIEW IF EXISTS painel_cartoes;
DROP VIEW IF EXISTS media_por_cliente;
DROP VIEW IF EXISTS media_por_cidade;

CREATE VIEW media_por_cliente AS
SELECT c.nome, AVG(p.valor) AS media
FROM clientes c JOIN parcelas p ON p.cliente_id = c.id
GROUP BY c.id ORDER BY media DESC;

CREATE VIEW media_por_cidade AS
SELECT c.cidade, ROUND(AVG(p.valor), 2) AS media
FROM clientes c JOIN parcelas p ON p.cliente_id = c.id
GROUP BY c.cidade ORDER BY media DESC;

CREATE VIEW painel_cartoes AS
SELECT 'Média das parcelas' AS cartao, ROUND(AVG(valor), 2) AS valor FROM parcelas
UNION ALL SELECT 'Clientes cadastrados', COUNT(*) FROM clientes
UNION ALL SELECT 'Sem compras', COUNT(*) FROM clientes
  WHERE id NOT IN (SELECT cliente_id FROM parcelas)
UNION ALL SELECT 'Aumento de limite', COUNT(*) FROM media_por_cliente WHERE media > 100;
""")
banco.close()

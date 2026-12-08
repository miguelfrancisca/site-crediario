# Copia as tabelas do Supabase para o arquivo crediario.db (SQLite).
import json, sqlite3, sys, urllib.request
from datetime import datetime
from pathlib import Path

# Log: cada execução deixa uma linha no log.txt, com data, hora e resultado.
LOG = Path(__file__).with_name("log.txt")
def anota(texto):
    with LOG.open("a", encoding="utf-8") as f:
        f.write(f"{datetime.now():%d/%m/%Y %H:%M:%S}  {texto}\n")
def falhou(tipo, erro, rastro):
    anota(f"ERRO: {erro}")
    sys.__excepthook__(tipo, erro, rastro)
sys.excepthook = falhou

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

# Procedures e functions do Supabase. O SQLite não executa procedures,
# então guardamos o código delas aqui, para consulta.
ROTINAS = [
    ("cadastrar_cliente", "procedure", "Cadastra um cliente novo", """CREATE PROCEDURE cadastrar_cliente(p_id INT, p_nome TEXT, p_cidade TEXT, p_limite INT)
LANGUAGE SQL
AS $$
  INSERT INTO clientes (id, nome, cidade, limite)
  VALUES (p_id, p_nome, p_cidade, p_limite);
$$;""", "CALL cadastrar_cliente(8, 'Helena Prado', 'Campinas', 500);"),
    ("pagar_parcela", "procedure", "Marca uma parcela como paga", """CREATE PROCEDURE pagar_parcela(p_id INT)
LANGUAGE SQL
AS $$
  UPDATE parcelas
  SET status = 'paga'
  WHERE id = p_id;
$$;""", "CALL pagar_parcela(2);"),
    ("aumentar_limite", "procedure", "Aumenta o limite de um cliente; recusa valor negativo", """CREATE OR REPLACE PROCEDURE aumentar_limite(p_id INT, p_valor INT)
LANGUAGE SQL
AS $$
  UPDATE clientes
  SET limite = limite + p_valor
  WHERE id = p_id
    AND p_valor > 0;
$$;""", "CALL aumentar_limite(8, 100);"),
    ("total_devido", "function", "Devolve quanto um cliente ainda deve (0 se nada)", """CREATE OR REPLACE FUNCTION total_devido(p_cliente_id INT)
RETURNS INT
LANGUAGE SQL
AS $$
  SELECT COALESCE(SUM(valor), 0)
  FROM parcelas
  WHERE cliente_id = p_cliente_id
    AND status <> 'paga';
$$;""", "SELECT total_devido(4);"),
]
banco = sqlite3.connect(Path(__file__).with_name("crediario.db"))
with banco:
    banco.executescript("""
DROP TABLE IF EXISTS rotinas_supabase;
CREATE TABLE rotinas_supabase (nome TEXT PRIMARY KEY, tipo TEXT, o_que_faz TEXT, codigo TEXT, exemplo_de_uso TEXT);
DROP VIEW IF EXISTS total_devido;
-- O mesmo resultado da function total_devido, para todos os clientes.
CREATE VIEW total_devido AS
SELECT c.id, c.nome,
       COALESCE(SUM(CASE WHEN p.status <> 'paga' THEN p.valor END), 0) AS devendo
FROM clientes c LEFT JOIN parcelas p ON p.cliente_id = c.id
GROUP BY c.id ORDER BY c.id;
""")
    banco.executemany("INSERT INTO rotinas_supabase VALUES (?,?,?,?,?)", ROTINAS)
print(f"rotinas_supabase: {len(ROTINAS)} códigos guardados")
banco.close()
# Plano de estudos: cada item do PLANO_DE_ESTUDOS.md vira uma linha da tabela plano_estudos.
plano = Path(__file__).with_name("PLANO_DE_ESTUDOS.md")
if plano.exists():
    itens, assunto = [], ""
    for linha in plano.read_text(encoding="utf-8").splitlines():
        if linha.startswith("### "):
            assunto = linha[4:]
        elif linha.startswith(("- [x] ", "- [ ] ")):
            itens.append((assunto, linha[6:], "estudado" if linha[3] == "x" else "a estudar"))
    banco = sqlite3.connect(Path(__file__).with_name("crediario.db"))
    with banco:
        banco.execute("DROP TABLE IF EXISTS plano_estudos")
        banco.execute("CREATE TABLE plano_estudos (assunto TEXT, tema TEXT, situacao TEXT)")
        banco.executemany("INSERT INTO plano_estudos VALUES (?,?,?)", itens)
    banco.close()
    print(f"plano_estudos: {len(itens)} temas")

anota(f"OK: {len(dados['clientes'])} clientes e {len(dados['parcelas'])} parcelas copiados")

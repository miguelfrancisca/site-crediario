-- Banco do Crediário Dona Márcia (dados fictícios)

CREATE TABLE clientes (
  id INTEGER PRIMARY KEY,
  nome TEXT,
  cidade TEXT,
  limite INTEGER
);

CREATE TABLE parcelas (
  id INTEGER PRIMARY KEY,
  cliente_id INTEGER REFERENCES clientes(id),
  numero INTEGER,
  valor INTEGER,
  status TEXT
);

ALTER TABLE clientes ENABLE ROW LEVEL SECURITY;
ALTER TABLE parcelas ENABLE ROW LEVEL SECURITY;

-- O site (visitante anônimo) pode ler, mas não pode alterar nada.
GRANT SELECT ON clientes, parcelas TO anon;
CREATE POLICY "Leitura publica" ON clientes FOR SELECT TO anon USING (true);
CREATE POLICY "Leitura publica" ON parcelas FOR SELECT TO anon USING (true);

INSERT INTO clientes VALUES
  (1, 'Ana Souza', 'Hortolândia', 1000),
  (2, 'Bruno Lima', 'Campinas', 800),
  (3, 'Carla Dias', 'Hortolândia', 1000),
  (4, 'Diego Rocha', 'Sumaré', 500),
  (5, 'Elisa Melo', 'Campinas', 1000),
  (6, 'Fábio Nunes', 'Campinas', 700);

INSERT INTO parcelas VALUES
  (1, 1, 1, 100, 'paga'),
  (2, 1, 2, 100, 'aberta'),
  (3, 2, 1, 80, 'paga'),
  (4, 2, 2, 80, 'atrasada'),
  (5, 3, 1, 150, 'paga'),
  (6, 3, 2, 150, 'paga'),
  (7, 4, 1, 50, 'atrasada'),
  (8, 4, 2, 50, 'atrasada'),
  (9, 5, 1, 200, 'aberta');

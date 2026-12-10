-- Treino de SQL: pedidos de um gerente, respondidos com consultas.
-- Todos os clientes e valores são fictícios.

-- 1. Nome e limite dos clientes que moram em Campinas
SELECT nome, limite
FROM clientes
WHERE cidade = 'Campinas';

-- 2. Clientes com limite acima de 700, do maior para o menor
SELECT nome, limite
FROM clientes
WHERE limite > 700
ORDER BY limite DESC;

-- 3. Quantos clientes há em cada cidade
SELECT cidade, COUNT(*)
FROM clientes
GROUP BY cidade;

-- 4. Quanto dinheiro há em cada status das parcelas
SELECT status, SUM(valor)
FROM parcelas
GROUP BY status;

-- 5. Valor médio das parcelas de cada cliente
SELECT cliente_id, AVG(valor)
FROM parcelas
GROUP BY cliente_id;

-- 6. Clientes com média das parcelas acima de 100 (HAVING filtra depois do GROUP BY)
SELECT cliente_id, AVG(valor)
FROM parcelas
GROUP BY cliente_id
HAVING AVG(valor) > 100;

-- 7. O mesmo pedido, com o nome do cliente (JOIN entre as duas tabelas)
SELECT clientes.nome, AVG(parcelas.valor)
FROM parcelas
JOIN clientes
ON parcelas.cliente_id = clientes.id
GROUP BY clientes.nome
HAVING AVG(parcelas.valor) > 100;

-- 8. Ranking dos clientes pelo limite (função de janela: empates dividem a posição)
SELECT
    nome,
    limite,
    RANK() OVER (ORDER BY limite DESC) AS posicao
FROM clientes;

-- 9. O Pedido 7 em duas etapas, com WITH (CTE): primeiro as médias, depois o filtro
WITH medias AS (
    SELECT
        cliente_id,
        AVG(valor) AS media_cliente
    FROM parcelas
    GROUP BY cliente_id
)
SELECT clientes.nome, medias.media_cliente
FROM medias
JOIN clientes ON medias.cliente_id = clientes.id
WHERE medias.media_cliente > 100;

-- 10. Parcelas com valor acima da média (subconsulta: o SELECT de dentro roda primeiro)
SELECT id, valor FROM parcelas WHERE valor > (SELECT AVG(valor) FROM parcelas);

-- 11. Categoria de cada cliente pelo limite (CASE: o primeiro WHEN verdadeiro vence)
SELECT
    nome,
    limite,
    CASE
        WHEN limite >= 1000 THEN 'ouro'
        WHEN limite >= 700 THEN 'prata'
        ELSE 'bronze'
    END AS categoria
FROM clientes;

-- 12. Numerar os clientes pelo limite, sem empates (ROW_NUMBER, com desempate pelo nome)
SELECT
    nome,
    limite,
    ROW_NUMBER() OVER (
        ORDER BY limite DESC, nome
    ) AS numero
FROM clientes;

-- 13. Valor da parcela anterior (LAG: pega o valor da linha de cima; a primeira fica NULL)
SELECT
    id,
    valor,
    LAG(valor) OVER (ORDER BY id) AS valor_anterior
FROM parcelas;

-- 14. Soma acumulada das parcelas (SUM com OVER: cada linha soma o próprio valor com tudo o que veio antes)
SELECT
    id,
    valor,
    SUM(valor) OVER (ORDER BY id) AS acumulado
FROM parcelas;

-- 15. Índice: deixar rápida a busca das parcelas de um cliente
-- Antes do índice, o plano mostra "SCAN parcelas" (lê todas as linhas).
EXPLAIN QUERY PLAN
SELECT * FROM parcelas WHERE cliente_id = 3;

CREATE INDEX IF NOT EXISTS idx_parcelas_cliente ON parcelas(cliente_id);

-- Depois do índice: "SEARCH parcelas USING INDEX idx_parcelas_cliente (cliente_id=?)" (vai direto).
EXPLAIN QUERY PLAN
SELECT * FROM parcelas WHERE cliente_id = 3;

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

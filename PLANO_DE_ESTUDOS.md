# Plano de estudos: Engenharia de Dados

Objetivo: chegar a uma vaga júnior em engenharia de dados, estudando de 1 a 2 horas por dia, com constância.
Cada fase vira um projeto no GitHub e um vídeo no TikTok [@bugounosdados](https://www.tiktok.com/@bugounosdados).

## O que já estudei

### Banco de dados na nuvem (Supabase / PostgreSQL)
- [x] Criar tabelas com chave primária e chave estrangeira (`clientes` e `parcelas`)
- [x] Regras de acesso (Row Level Security): o visitante lê, mas não altera
- [x] API REST gerada pelo Supabase, usada pelo site e pelo pipeline

### SQL
- [x] `SELECT`, `WHERE`, `ORDER BY`
- [x] `COUNT`, `SUM`, `AVG` com `GROUP BY`
- [x] `HAVING` (filtrar depois de agrupar)
- [x] `JOIN` e `LEFT JOIN`
- [x] `INSERT`, `UPDATE`, `DELETE` (e o perigo do `UPDATE` sem `WHERE`)
- [x] Função de janela `RANK()` (e a diferença para `DENSE_RANK()`)
- [x] Views no SQLite
- [x] Procedures e functions, `CALL`, `CREATE OR REPLACE`, `COALESCE` ([sql-procedures](https://github.com/miguelfrancisca/sql-procedures))

### Power BI
- [x] Conexão com o Supabase (PostgreSQL) e Power Query
- [x] Relacionamento entre tabelas (e o erro de ligar `id` com `id`)
- [x] Medidas em DAX: `COUNTROWS`, `DISTINCTCOUNT`, `FILTER`, `CALCULATE`
- [x] Painel com dois gráficos e quatro cartões

### Python e Pandas
- [x] Ler planilha (`read_excel`) e banco (`read_sql`)
- [x] Limpar dados: `strip`, `drop_duplicates`, `title`, `replace`, `astype`
- [x] Contar e agrupar: `value_counts`, `groupby().size()`
- [x] Gravar no banco com `to_sql`

### Pipeline (ETL)
- [x] Extrair do Supabase, transformar em views, carregar no SQLite (`crediario/atualizar.py`)
- [x] Agendamento diário às 8h no Agendador de Tarefas do Windows, inclusive se o computador estava desligado
- [x] Log de cada execução, com OK ou ERRO; se falhar, o banco não muda

### Git e GitHub
- [x] `clone`, `status`, `add`, `commit`, `push`
- [x] E-mail escondido nos commits (`noreply`)
- [x] Site publicado no GitHub Pages

### Erros que encontrei e resolvi
- [x] Dados triplicados: o banco somou 540 em vez de 180 → chave primária
- [x] Power BI ligou `id` com `id`: a parcela do Bruno ia para a Carla → `clientes.id = parcelas.cliente_id`
- [x] "Igor Castro" repetido por causa de espaços escondidos → `strip()` antes de `drop_duplicates()`

## O que vou estudar

Cada aula tem 1 a 2 horas e é feita primeiro em **SQL** e depois em **Python**, fazendo a mesma coisa.
Uma aula por dia: a primeira aula sem [x] é a de **hoje**, e a seguinte é a de **amanhã**.

### Parte 0: Terminar o SQL avançado
- [x] `WITH` (CTE): Pedido 9
- [x] Subconsulta: Pedido 10
- [x] `CASE`: Pedido 11
- [x] `ROW_NUMBER` / `sort_values`: Pedido 12
- [x] Aula 1: `LAG` no SQL e `shift` no Python (comparar com a linha de cima)
- [x] Aula 2: Soma acumulada: `SUM() OVER (ORDER BY ...)` no SQL e `cumsum()` no Python
- [x] Aula 3: Índices: `CREATE INDEX` e `EXPLAIN QUERY PLAN` (deixar a consulta rápida)

### Projeto e-commerce, versão 1: Python + SQL no meu computador
Dados reais da Olist (e-commerce brasileiro, Kaggle): pedidos, clientes, produtos, pagamentos, entregas e avaliações.
Camadas: **bronze** (dados brutos), **prata** (limpos e validados), **ouro** (tabelas de análise).

### Parte 1: Preparar o projeto
- [x] Aula 4: Entender o negócio e baixar os dados da Olist; conhecer as tabelas e como se ligam
- [x] Aula 5: Criar o repositório [ecommerce-data-platform](https://github.com/miguelfrancisca/ecommerce-data-platform) no GitHub (git init, remote, push)
- [x] Aula 6: Python de verdade: funções, `if` e `for` (ler os 9 arquivos CSV da Olist de uma vez)

### Parte 2: Camada bronze (dados brutos)
- [x] Aula 7: Carregar todos os CSVs no banco sem mudar nada (`for` + `to_sql`), com prefixo `bronze_` e conferência no SQL (`UNION ALL`)
- [x] Aula 8: `try/except` e log (`logging`); conferir se o número de linhas da bronze bate com os arquivos

### Parte 3: Camada prata (limpar e validar)
- [x] Aula 9: Limpar clientes e produtos: CEP com zero (`printf`/`zfill`), nomes, nulos (`COALESCE`/`fillna`), duplicados e tipos
- [x] Aula 10: Pedidos e datas: `to_datetime` no Python e funções de data no SQL (`DATE`, `strftime`, `julianday`); dias de entrega e atrasos
- [ ] Aula 11: Qualidade de dados: nulos, chaves sem par, valores negativos e testes automáticos
- [ ] Aula 12: Modelagem dimensional (Kimball): tabela fato (pedidos) e dimensões (clientes, produtos, datas): star schema

### Parte 4: Camada ouro (responder perguntas)
- [ ] Aula 13: Vendas por mês, crescimento com `LAG` e acumulado do ano
- [ ] Aula 14: Produtos mais vendidos por categoria com `ROW_NUMBER`
- [ ] Aula 15: Clientes recorrentes com `WITH` e `CASE`
- [ ] Aula 16: Atrasos nas entregas: data prometida contra data entregue
- [ ] Aula 17: Índices nas tabelas ouro e comparação de tempo

### Parte 5: Automatizar e mostrar
- [ ] Aula 18: Juntar tudo num `pipeline.py`: bronze → prata → ouro, com log
- [ ] Aula 19: Agendar o pipeline e testar uma falha de propósito
- [ ] Aula 20: Dashboard no Power BI com as quatro perguntas
- [ ] Aula 21: README caprichado, commit e vídeo no TikTok: **versão 1 pronta!**

### Parte 6: Versão 2, dbt
- [ ] Aula 22: O que é dbt; instalar e criar o projeto
- [ ] Aula 23: Passar as tabelas prata para modelos dbt
- [ ] Aula 24: Passar as tabelas ouro para modelos dbt, com `ref()`
- [ ] Aula 25: Testes do dbt (`unique`, `not_null`) e documentação; vídeo no TikTok

### Parte 7: Versão 3, Docker e Airflow
- [ ] Aula 26: Docker: o que é, instalar e rodar o primeiro contêiner
- [ ] Aula 27: Empacotar o pipeline num contêiner
- [ ] Aula 28: Airflow: subir com Docker e entender DAG e tarefas
- [ ] Aula 29: Criar a DAG bronze → prata → ouro, com nova tentativa se falhar
- [ ] Aula 30: Carga incremental: trazer só os pedidos novos; vídeo no TikTok

### Parte 8: Versão 4, AWS
- [ ] Aula 31: Conta gratuita na AWS, alerta de custo e o que é Data Lake
- [ ] Aula 32: Guardar bronze, prata e ouro no S3
- [ ] Aula 33: Rodar o pipeline na nuvem com Lambda
- [ ] Aula 34: Consultar a camada ouro com SQL no Athena ou Redshift e ligar o Power BI; vídeo no TikTok

### Parte 9: Versão 5, Spark
- [ ] Aula 35: O que é Spark e por que existe; instalar o PySpark
- [ ] Aula 36: Refazer a camada prata em PySpark
- [ ] Aula 37: Formatos Parquet e Delta
- [ ] Aula 38: Refazer a camada ouro em Spark SQL
- [ ] Aula 39: Projeto final no GitHub, vídeo e projeto no currículo: **projeto completo!**

### Parte 10: Tempo real com Kafka (avançado)
- [ ] Aula 40: O que é streaming (tempo real) e batch (em lotes, como o pipeline das 8h)
- [ ] Aula 41: Kafka com Docker: produtor e consumidor de mensagens
- [ ] Aula 42: Simular pedidos da Olist chegando em tempo real
- [ ] Aula 43: Gravar esses pedidos na camada bronze, conforme chegam

### Junto com tudo
- [ ] Git no dia a dia: um commit no fim de cada aula
- [ ] Inglês técnico, aos poucos (ler a documentação de cada ferramenta)
- [ ] Começar a mandar currículo para vagas júnior a partir da versão 1

**Próxima aula:** Aula 11, qualidade de dados: nulos, chaves sem par, valores negativos, dados contraditórios (8 entregues sem data, 6 cancelados com entrega) e testes automáticos. Também: revisar o currículo.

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

### Fase 1: Base forte (agora)
- [ ] SQL avançado: `WITH` (CTE), subconsultas, `CASE`, `LAG`, `ROW_NUMBER`, soma acumulada, índices
- [ ] Python de verdade: funções, `if`, `for`, `try/except`, ler dados de APIs
- [ ] Git e terminal no dia a dia

### Fase 2: Modelagem de dados
- [ ] Normalização, chaves, tabelas fato e dimensão (star schema)
- [ ] dbt: transformar dados com SQL

### Fase 3: Pipelines profissionais
- [ ] Airflow: orquestrar vários pipelines
- [ ] Carga incremental: copiar só o que mudou
- [ ] Qualidade de dados: testes automáticos

### Fase 4: Nuvem e Docker
- [ ] Docker: empacotar o pipeline
- [ ] Nuvem: AWS, Google Cloud ou Azure (BigQuery, S3, Data Lake)

### Fase 5: Big data
- [ ] Spark (PySpark)
- [ ] Formatos Parquet e Delta

### Junto com tudo
- [ ] Inglês técnico, aos poucos
- [ ] Portfólio: um projeto no GitHub e um vídeo por fase

**Próximo passo:** `WITH` (CTE).

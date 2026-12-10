# Estudo de Engenharia e Ciência de Dados

**Projeto: Crediário Dona Márcia.** Site que mostra os clientes e as parcelas de um crediário, com os dados lidos de um banco PostgreSQL na nuvem (Supabase).

**Plano de estudos:** [o que já estudei e o que vem a seguir](PLANO_DE_ESTUDOS.md)

**Página dos estudos:** https://miguelfrancisca.github.io/site-crediario/estudos/

**Site do crediário:** https://miguelfrancisca.github.io/site-crediario/

Todos os clientes e valores são fictícios.

## O que o site faz

- Mostra o total em atraso, em aberto e já recebido.
- Lista cada cliente com cidade, limite e parcelas.
- Filtra os clientes com atraso ou sem compras.
- Busca por nome ou cidade, com ou sem acento.
- Funciona no computador e no celular.

## O que foi feito

1. **Banco de dados:** criação das tabelas `clientes` e `parcelas` no Supabase, ligadas por chave estrangeira, e cadastro dos dados de exemplo.
2. **Site:** página em HTML, CSS e JavaScript, sem frameworks.
3. **Publicação:** código no GitHub e site no ar pelo GitHub Pages.
4. **Ligação com o banco:** o site passou a ler os dados direto do Supabase. Uma compra nova cadastrada no banco aparece ao recarregar a página.
5. **Segurança:** o visitante pode ler os dados, mas não pode alterar. A gravação como visitante foi testada, e o banco recusou.
6. **Power BI:** um painel passou a ler as mesmas tabelas do Supabase, com dois gráficos (média por cliente e por cidade) e quatro cartões: média das parcelas, clientes cadastrados, aumento de limite e sem compras. Os dois últimos usam medidas em DAX, que estão na [página dos estudos](https://miguelfrancisca.github.io/site-crediario/estudos/). O arquivo do painel não está neste repositório.
7. **Python:** limpeza de uma planilha com Pandas (linhas repetidas, espaços, maiúsculas e valores em texto) e gravação em um banco SQLite.
8. **Painel na web:** a página dos estudos lê o Supabase e mostra os mesmos números do Power BI, com filtro por cidade.
9. **Treino de SQL:** quinze pedidos de um gerente, respondidos com filtros, ordenação, contagem, soma, média, HAVING, JOIN e função de janela (RANK), WITH (CTE), subconsulta, CASE, ROW_NUMBER, LAG, soma acumulada e índices.
10. **Pipeline (ETL):** o `crediario/atualizar.py` extrai os dados do Supabase, cria as views e carrega tudo no SQLite. O Agendador de Tarefas do Windows roda o `atualizar.bat` todo dia às 8h, e cada execução fica anotada em um `log.txt`. Se a internet falhar, o banco não é alterado.
11. **Procedures e functions:** ficam no repositório [sql-procedures](https://github.com/miguelfrancisca/sql-procedures).

## Como funciona

```
Supabase (PostgreSQL) → API REST → site no GitHub Pages
                                 → painel no Power BI
                                 → painel na página dos estudos
```

| Arquivo | Conteúdo |
|---|---|
| `PLANO_DE_ESTUDOS.md` | O que já estudei e o que vou estudar |
| `index.html` | A página: estrutura, visual e código |
| `estudos/index.html` | A página dos estudos, com o painel ligado ao banco |
| `config.js` | Endereço do banco e chave pública |
| `banco.sql` | Tabelas, permissões e dados iniciais |
| `sql/treino.sql` | Treino de SQL |
| `python/aula1.ipynb` | Limpeza da planilha com Pandas, passo a passo |
| `python/clientes_por_cidade.py` | Conta os clientes por cidade, lendo do SQLite com Pandas |
| `python/pedido12_row_number.py` | O Pedido 12 do treino de SQL, feito em Pandas |
| `python/pedido13_lag.py` | O Pedido 13 do treino de SQL (LAG), feito em Pandas com `shift` |
| `python/pedido14_soma_acumulada.py` | O Pedido 14 do treino de SQL (soma acumulada), feito em Pandas com `cumsum` |
| `python/pedido15_indice.py` | O Pedido 15 do treino de SQL: mede a velocidade de uma busca em 1 milhão de linhas, sem e com índice |
| `python/planilha.xlsx` | A planilha com erros usada no exercício |
| `crediario/atualizar.py` | Copia os dados do Supabase para o SQLite |
| `crediario/crediario.db` | O banco SQLite, para abrir no DB Browser |

A chave em `config.js` é a pública, feita para ficar visível no site. O que ela permite é controlado pelas regras de acesso do banco (Row Level Security).

## Como usar em outro projeto

1. Crie um projeto no [Supabase](https://supabase.com) e rode o `banco.sql` no SQL Editor.
2. Coloque o endereço do projeto e a chave pública (`sb_publishable_...`) no `config.js`.
3. Abra o `index.html` no navegador.

Com o endereço e a chave vazios no `config.js`, o site mostra dados de exemplo.

## Próximo passo

Continuar em Python e Pandas, e depois automatizar o caminho dos dados.

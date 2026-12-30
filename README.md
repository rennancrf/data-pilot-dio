# Data Pilot

Painel de vendas em Python + Streamlit que também conversa em português. O Python calcula as métricas e a IA apenas escolhe a ferramenta certa e explica os números: o modelo não inventa dados.

## O que faz

- **Painel**: cards de receita total, pedidos, ticket médio e receita média por cliente, filtro por categoria e gráfico Plotly de receita por mês.
- **Converse com os dados**: chat em que o modelo decide qual ferramenta chamar para responder à pergunta.

## Dados

- Origem: planilha de vendas de uma loja (`data/sales.csv`), com 30 pedidos de 2025, 5 categorias e status `concluido`/`cancelado`.
- `src/etl.py` lê o CSV bruto, converte datas, padroniza o status, remove duplicados, cria as colunas `mes` e `receita` e salva `data_processed/sales_clean.csv` com `;` como separador e vírgula como decimal. O app lê esse arquivo tratado no mesmo formato.
- As métricas consideram apenas pedidos concluídos (a taxa de cancelamento é a exceção: compara cancelados com o total).

## Como rodar

Pré-requisitos: Python 3 e as dependências:

```bash
pip install streamlit pandas plotly openrouter python-dotenv
```

1. Reprocesse os dados, se necessário:

   ```bash
   python src/etl.py
   ```

2. Crie o `.env` a partir do exemplo e preencha sua chave do [OpenRouter](https://openrouter.ai):

   ```bash
   cp .env.example .env
   ```

   ```
   OPENROUTER_API_KEY=sua_chave_aqui
   OPENROUTER_MODEL=openrouter/free
   ```

   O `.env` contém sua chave e não deve ser versionado; apenas o `.env.example` vai para o repositório. O modelo gratuito tem limite de uso e pode falhar às vezes. Se trocar de modelo, confira no OpenRouter se ele suporta chamada de ferramentas.

3. Rode o app com o Streamlit (não como script Python comum):

   ```bash
   streamlit run main.py
   ```

  ## Ferramentas do modelo
  
  | Ferramenta | O que retorna |
  | --- | --- |
  | `sales_summary` | Resumo consolidado: pedidos concluídos, receita total, pedidos, produtos vendidos, clientes únicos, ticket médio e receita média por cliente |
  | `monthly_revenue` | Receita de pedidos concluídos agrupada por mês |
  | `cancellation_fee` | Taxa de cancelamento dos pedidos, em percentual |
  
  O modelo recebe a pergunta e a lista de ferramentas, escolhe uma ou mais, e `execute_tool` roda a função correspondente em `src/metrics.py`. O resultado volta como JSON e o modelo só redige a resposta com base nele.
  
  ## Melhoria escolhida - Receita média por cliente. 
  Calculada em `average_revenue_per_client` (`src/metrics.py`) como receita total dos pedidos concluídos dividida pelo número de clientes únicos. No Streamlit, virou um card ao lado de pedidos e ticket médio, que acompanha o filtro de categoria. No chat, também está disponível dentro de `sales_summary`, então basta perguntar, por exemplo: *"Qual é a receita média por cliente?"*
  
  ## Estrutura
  
  ```
  |___data/
  │   |___sales.csv                 # Dados originais
  |___data_processed/
  │   |___sales_clean.csv           # Dados tratados para o Dashboard
  |___src/
  │   |___app.py                    # Interface Streamlit e visualizações
  │   |___llm.py                    # Integração com OpenRouter e contexto do chat
  │   |___metrics.py                # Cálculo das métricas de vendas
  │   |___etl.py                    # Extração, limpeza e carga (ETL) da base de dados
  |___main.py                       # Arquivo de execução do aplicativo
  |___.env.example                  # Exemplo de configuração do OpenRouter
  ```

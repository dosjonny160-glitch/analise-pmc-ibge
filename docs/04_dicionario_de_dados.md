# 04. Dicionário de dados

O dicionário tabular também está disponível em [dicionario_dados.csv](../data/metadata/dicionario_dados.csv).

## 1. Série mensal nacional
Arquivo: data/processed/pmc_brasil_mensal_2021_2026.csv

| Campo | Tipo | Unidade/formato | Definição |
|---|---|---|---|
| data_referencia | Data | YYYY-MM-DD | Primeiro dia do mês de referência |
| ano | Inteiro | Ano | Ano da observação |
| mes_numero | Inteiro | 1–12 | Número do mês |
| mes | Texto | Português | Nome do mês |
| mes_ano | Texto | mmm/aa | Rótulo curto para visualização |
| variacao_mensal_ajustada_pct | Decimal | % | Variação M/M-1 com ajuste sazonal |
| variacao_interanual_pct | Decimal | % | Variação M/M-12 |
| fonte | Texto | — | Identificação da pesquisa e da instituição |
| url_fonte | URL | — | Link para a tabela SIDRA |
| url_extracao | URL | — | Endereço utilizado na consulta do snapshot |

**Chave lógica:** data_referencia.  
**Cobertura:** 70 meses, de janeiro/2021 a outubro/2026.  
**Granularidade:** uma observação por mês para o Brasil.

## 2. Recorte por Unidade da Federação
Arquivo: data/processed/pmc_ufs_outubro_2026.csv

| Campo | Tipo | Unidade/formato | Definição |
|---|---|---|---|
| ranking_mensal | Inteiro | Posição | Ranking decrescente da taxa M/M-1 ajustada |
| ranking_interanual | Inteiro | Posição | Ranking decrescente da taxa M/M-12 |
| uf | Texto | Sigla | Sigla da Unidade da Federação |
| unidade_federativa | Texto | — | Nome da Unidade da Federação |
| data_referencia | Data | YYYY-MM-DD | Mês de referência |
| variacao_mensal_ajustada_pct | Decimal | % | Variação M/M-1 com ajuste sazonal |
| diferenca_mensal_vs_brasil_pp | Decimal | p.p. | Taxa M/M-1 da UF menos taxa do Brasil |
| variacao_interanual_pct | Decimal | % | Variação M/M-12 |
| diferenca_interanual_vs_brasil_pp | Decimal | p.p. | Taxa M/M-12 da UF menos taxa do Brasil |
| variacao_acumulada_ano_pct | Decimal | % | Acumulado no ano divulgado pelo IBGE |
| variacao_ultimos_12_meses_pct | Decimal | % | Acumulado em 12 meses divulgado pelo IBGE |
| url_fonte | URL | — | Publicação oficial usada como referência |
| url_extracao | URL | — | Endpoints consultados na extração, quando aplicável |

**Chave lógica:** uf + data_referencia.  
**Cobertura:** 27 UFs em outubro/2026.  
**Granularidade:** uma observação por UF.

## 3. Indicadores nacionais do mês de referência
Arquivo: data/processed/indicadores_brasil_outubro_2026.csv

| Campo | Tipo | Unidade/formato | Definição |
|---|---|---|---|
| data_referencia | Data | YYYY-MM-DD | Mês de referência |
| indicador | Texto | — | Nome da taxa publicada |
| valor_pct | Decimal | % | Valor do indicador |
| base_comparacao | Texto | — | Período usado na comparação |
| codigo_variavel_sidra | Texto | Código | Identificador da variável no SIDRA |
| url_fonte | URL | — | Caderno oficial do IBGE |

O arquivo contém quatro linhas: M/M-1 ajustada, M/M-12, acumulado no ano e acumulado em 12 meses.

## 4. Resumo anual descritivo
Arquivo: data/processed/resumo_anual.csv

| Campo | Tipo | Definição |
|---|---|---|
| ano | Inteiro | Ano de referência |
| meses_observados | Inteiro | Quantidade de meses disponíveis |
| media_mensal_ajustada_pct | Decimal (%) | Média aritmética das taxas M/M-1 |
| media_interanual_pct | Decimal (%) | Média aritmética das taxas M/M-12 |
| meses_com_alta | Inteiro | Meses com taxa M/M-1 positiva |
| meses_com_queda | Inteiro | Meses com taxa M/M-1 negativa |
| meses_estaveis | Inteiro | Meses com taxa M/M-1 igual a zero |
| melhor_mes | Texto | Mês com maior taxa M/M-1 |
| melhor_variacao_pct | Decimal (%) | Maior taxa M/M-1 no ano |
| pior_mes | Texto | Mês com menor taxa M/M-1 |
| pior_variacao_pct | Decimal (%) | Menor taxa M/M-1 no ano |
| tipo_periodo | Texto | Ano completo ou período parcial |

**Atenção:** médias mensais e contagem de sinais são estatísticas descritivas do projeto. Não substituem os acumulados oficiais da PMC.

## 5. Convenções numéricas
- Percentual: valor numérico em pontos percentuais de taxa; 1.7 deve ser apresentado como 1,7%.
- Ponto percentual: diferença aritmética entre duas taxas expressas em percentual; -2.4 deve ser apresentado como -2,4 p.p.
- Datas: ISO 8601, com dia fixado em 01 para identificar o mês.
- Ausência de dado: não preencher automaticamente com zero. Zero é um valor e ausência é uma condição diferente.

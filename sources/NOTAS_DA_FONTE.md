# Fontes e procedência

**Snapshot:** 22/12/2026  
**Último mês de referência:** outubro/2026  
**Pesquisa:** Pesquisa Mensal de Comércio (PMC)  
**Tabela:** SIDRA 8880 — varejo restrito, volume de vendas.

## Fontes primárias

1. [IBGE — Pesquisa Mensal de Comércio](https://www.ibge.gov.br/estatisticas/economicas/comercio/9227-pesquisa-mensal-de-comercio.html)
2. [IBGE/SIDRA — tabela 8880](https://sidra.ibge.gov.br/tabela/8880)
3. [API SIDRA — endpoint de valores](https://apisidra.ibge.gov.br/)
4. [IBGE — caderno de indicadores da PMC, outubro/2026](https://ftp.ibge.gov.br/Comercio_e_Servicos/Pesquisa_Mensal_de_Comercio/Fasciculo_Indicadores_IBGE/pmc_202610caderno.pdf)

O caderno de outubro/2026 foi publicado em 08/12/2026. A Tabela 2 apresenta as variações M/M-1, M/M-12, acumulada no ano e acumulada em 12 meses para Brasil e Unidades da Federação. A Tabela 1 apresenta os mesmos quatro indicadores para o Brasil.

## Variáveis e classificação SIDRA

| Código | Indicador |
|---|---|
| 11708 | Variação M/M-1 com ajuste sazonal |
| 11709 | Variação M/M-12 |
| 11710 | Variação acumulada no ano |
| 11711 | Variação acumulada em 12 meses |

- Tabela: \`8880\`.
- Classificação: \`11046\` — tipos de índice.
- Categoria: \`56734\` — índice de volume de vendas no comércio varejista.

## Procedência do snapshot

A série mensal nacional de 2021 a 2026 que acompanha a primeira versão deste repositório foi compilada por meio da interface de consulta da Quantilica, que identifica a tabela 8880 e os dados do IBGE/SIDRA. A interface auxiliar utilizada foi:

- [Quantilica — explorador da tabela 8880](https://quantilica.com/ibge-sidra/tabelas/8880/comercio-varejista)

Essa interface não é a fonte estatística primária e não é apresentada como tal. Os indicadores de outubro/2026 no arquivo regional e no resumo nacional foram conferidos com o caderno oficial do IBGE. Para obter a série sem intermediários, execute \`scripts/extrair_sidra.py\`: o script consulta diretamente os endpoints da API oficial para as quatro variáveis e atualiza os CSVs processados.

## Arquivos de dados

- \`pmc_brasil_mensal_2021_2026.csv\`: série nacional mensal com M/M-1 e M/M-12.
- \`pmc_ufs_outubro_2026.csv\`: quatro indicadores de outubro/2026 por UF, rankings e diferenças em relação ao Brasil.
- \`indicadores_brasil_outubro_2026.csv\`: indicadores oficiais do Brasil para outubro/2026.
- \`resumo_anual.csv\`: estatísticas descritivas calculadas pelo projeto; não corresponde a uma tabela publicada pelo IBGE.

## Limitações

A PMC segue o universo e os critérios de seleção definidos pelo IBGE; não representa todos os estabelecimentos ou o comércio informal. O indicador utilizado é volume de vendas, não receita nominal. As séries conjunturais podem passar por revisões. Registre a data de extração e confira as diferenças sempre que atualizar os dados.


## Atualizações via API SIDRA

A atualização automatizada utiliza diretamente a API oficial do IBGE em https://apisidra.ibge.gov.br/ e registra, em cada linha extraída, a URL da consulta. O primeiro snapshot deste repositório teve etapa auxiliar documentada acima; atualizações subsequentes são obtidas pela API oficial e validadas contra os controles do caderno da PMC.

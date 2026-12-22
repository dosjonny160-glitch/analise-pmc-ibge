# Bases processadas

Os arquivos estão em CSV UTF-8 com cabeçalho. As taxas são armazenadas como pontos percentuais: `0.1` representa `0,1%`.

| Arquivo | Granularidade | Conteúdo |
|---|---|---|
| `pmc_brasil_mensal_2021_2026.csv` | Mês / Brasil | Variações M/M-1 ajustada e M/M-12, jan/2021–out/2026 |
| `pmc_ufs_outubro_2026.csv` | UF / out/2026 | Quatro indicadores, rankings e diferenças para o Brasil |
| `indicadores_brasil_outubro_2026.csv` | Indicador / Brasil | Quatro indicadores nacionais do mês de referência |
| `resumo_anual.csv` | Ano / Brasil | Médias, frequência de altas e quedas e meses extremos |

## Chaves e granularidade

- Série nacional: `data_referencia` identifica o mês e deve ser única.
- Série estadual: `uf` identifica a Unidade da Federação; o período do snapshot é `2026-10-01`.
- Indicadores nacionais: `indicador` identifica a métrica e o período é `2026-10-01`.
- Resumo anual: `ano` identifica o ano-calendário. 2026 é período parcial (janeiro a outubro).

## Procedência

As URLs de referência e extração acompanham as bases. A série nacional histórica do snapshot foi compilada por interface auxiliar do SIDRA; o corte estadual e os indicadores de outubro/2026 foram conferidos com a publicação oficial do IBGE. Consulte `sources/NOTAS_DA_FONTE.md`.

Para reprodução da coleta primária, use `python scripts/extrair_sidra.py`. Após uma atualização de período, revise o snapshot completo e os controles documentados antes de publicar.

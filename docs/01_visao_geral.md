# 01. Visão geral do projeto

## Contexto
A Pesquisa Mensal de Comércio (PMC), produzida pelo Instituto Brasileiro de Geografia e Estatística (IBGE), acompanha a evolução do comércio varejista brasileiro por meio de indicadores de receita nominal e volume de vendas. Este projeto utiliza o indicador de **volume de vendas do varejo restrito**, disponibilizado na tabela 8880 do Sistema IBGE de Recuperação Automática (SIDRA).

O objetivo é transformar dados estatísticos públicos em uma leitura analítica objetiva, com rastreabilidade da fonte, regras de interpretação explícitas e arquivos que permitam reproduzir as etapas principais.

## Objetivo geral
Analisar a evolução do volume de vendas do comércio varejista no Brasil entre janeiro de 2021 e outubro de 2026 e comparar os resultados das 27 Unidades da Federação no mês de outubro de 2026.

## Objetivos específicos
- Acompanhar as variações mensais e interanuais da série nacional.
- Descrever a distribuição das taxas entre as Unidades da Federação.
- Comparar os resultados do Ceará com os indicadores nacionais.
- Diferenciar as bases de comparação mensal, interanual e acumuladas.
- Disponibilizar dados tratados, documentação, consultas e controles de qualidade.

## Público-alvo
O material foi organizado para leitores interessados em análise econômica, indicadores conjunturais, exploração de dados públicos e visualização de informações. Também pode ser utilizado como estudo de portfólio para demonstrar um fluxo de análise de dados com Excel, Power BI e Python.

## Entregáveis

| Entregável | Finalidade |
|---|---|
| Dashboard em Excel | Apresentar indicadores e comparações em uma visão consolidada |
| Arquivos CSV | Disponibilizar as tabelas usadas na análise |
| Dicionário de dados | Definir campos, tipos e unidades |
| Documentação metodológica | Explicar fonte, escopo e regras de interpretação |
| Scripts Python | Consultar dados, recalcular estatísticas e validar arquivos |
| Consultas Power Query | Apoiar a ingestão dos dados no Power BI |
| Medidas DAX e tema | Apoiar a construção do modelo e dos visuais |

## Escopo do indicador
O estudo utiliza o índice de volume de vendas do comércio varejista (varejo restrito). Não utiliza o índice de receita nominal como medida principal. Assim, os resultados percentuais não devem ser descritos como faturamento em reais.

## Responsabilidade analítica
Os resultados são descritivos e se referem aos períodos explicitamente indicados. O projeto não estabelece causalidade, não estima impactos de políticas públicas e não realiza projeções. Qualquer interpretação deve considerar o universo, as definições e as revisões da pesquisa original do IBGE.

## Navegação
- [Escopo e regras de negócio](02_escopo_e_regras.md)
- [Metodologia](03_metodologia.md)
- [Dicionário de dados](04_dicionario_de_dados.md)
- [Resultados e insights](05_resultados_e_insights.md)
- [Qualidade e validação](06_qualidade_e_validacao.md)
- [Modelo Power BI](07_modelo_power_bi.md)
- [Notas de fonte e procedência](../sources/NOTAS_DA_FONTE.md)

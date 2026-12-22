# 07. Modelo Power BI

## 1. Objetivo
Os arquivos da pasta powerbi/ fornecem a camada de consulta, medidas e tema visual para a montagem de um relatório no Power BI Desktop.

**Status:** os arquivos-fonte M, DAX e JSON estão disponíveis. O arquivo binário PBIX não está incluído neste repositório. Portanto, o relatório Power BI ainda depende de montagem, atualização e validação no Power BI Desktop.

## 2. Arquitetura de consultas

| Arquivo | Nome da consulta sugerido | Responsabilidade |
|---|---|---|
| fnSIDRA.m | fnSIDRA | Função auxiliar de requisição e leitura da API do SIDRA |
| Brasil_PMC.m | Brasil_PMC | Indicadores nacionais |
| UF_PMC_Out2026.m | UF_PMC_Out2026 | Recorte das 27 UFs em outubro/2026 |
| Medidas_DAX.dax | — | Medidas de apoio aos cartões e visuais |
| tema_pmc.json | — | Configuração visual do relatório |

## 3. Configuração inicial
1. Abra o Power BI Desktop.
2. Selecione **Transformar dados**.
3. Crie uma consulta em branco e abra o **Editor Avançado**.
4. Cole o conteúdo de fnSIDRA.m e nomeie a consulta como fnSIDRA.
5. Repita o procedimento para Brasil_PMC.m e nomeie a consulta como Brasil_PMC.
6. Repita o procedimento para UF_PMC_Out2026.m e nomeie a consulta como UF_PMC_Out2026.
7. Selecione **Fechar e Aplicar**.
8. Revise os tipos de dados antes de criar os visuais.

## 4. Tipos de dados recomendados

| Campo | Tipo |
|---|---|
| data_referencia | Data |
| ano, mes_numero | Número inteiro |
| uf, unidade_federativa | Texto |
| Taxas percentuais | Número decimal |
| Diferenças em p.p. | Número decimal |
| Rankings | Número inteiro |

Configure a ordenação de mes_ano por data_referencia para manter a sequência temporal correta.

## 5. Páginas recomendadas

### Página 1 — Visão Brasil
**Objetivo:** apresentar a evolução nacional e o comportamento recente.

Visuais recomendados:
- Cartões M/M-1, M/M-12, acumulado no ano e acumulado em 12 meses.
- Gráfico de linhas para a variação M/M-1 ajustada.
- Gráfico de linhas para a variação M/M-12.
- Segmentador de período, caso a série esteja carregada integralmente.

### Página 2 — Comparativo estadual
**Objetivo:** comparar as taxas das 27 UFs no mês de referência.

Visuais recomendados:
- Barras horizontais da variação M/M-1 ajustada.
- Barras horizontais da variação M/M-12.
- Tabela com acumulado no ano e acumulado em 12 meses.
- Destaque visual para o Ceará.
- Linha de referência nacional, quando aplicável.

## 6. Regras de exibição
- Incluir a base da comparação no título ou subtítulo.
- Mostrar o mês de referência em todos os indicadores do recorte estadual.
- Formatar taxa como percentual e diferença como ponto percentual.
- Ordenar as barras pela taxa do indicador em exibição.
- Não combinar taxas de bases distintas no mesmo eixo sem distinção clara.
- Identificar 2026 como parcial na análise anual.
- Exibir a fonte IBGE/SIDRA e a data do snapshot.

## 7. Validação antes de salvar
- Brasil: +0,1% M/M-1; +1,7% M/M-12; +1,7% acumulado no ano; +1,7% em 12 meses.
- Ceará: +0,2% M/M-1; -0,7% M/M-12; +3,0% acumulado no ano; +3,2% em 12 meses.
- Base estadual: 27 UFs distintas.
- Série nacional: 70 observações, de janeiro/2021 a outubro/2026.
- Revisar ordenação de datas, unidades e rótulos.
- Conferir os indicadores com o caderno oficial de outubro/2026.

## 8. Limitação do entregável
Este repositório documenta e disponibiliza os arquivos-fonte usados na preparação do modelo. O relatório só deve ser considerado concluído depois da construção do arquivo PBIX, atualização bem-sucedida e conferência dos resultados no Power BI Desktop.

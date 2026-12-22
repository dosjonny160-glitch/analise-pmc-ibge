# Modelo analítico no Power BI

Os arquivos desta pasta permitem montar o modelo no Power BI Desktop a partir da API oficial do SIDRA. O projeto não inclui arquivo PBIX; o relatório só deve ser considerado concluído depois de criado, atualizado e salvo no Power BI Desktop.

## Consultas

Crie três consultas em branco no Power BI:

1. **fnSIDRA:** cole fnSIDRA.m no Editor Avançado e nomeie a consulta como fnSIDRA.
2. **Brasil_PMC:** cole Brasil_PMC.m e nomeie a consulta como Brasil_PMC. A consulta recupera as variáveis 11708, 11709, 11710 e 11711 para o Brasil.
3. **UF_PMC_Out2026:** cole UF_PMC_Out2026.m e nomeie a consulta como UF_PMC_Out2026. Ela compara as 27 UFs em outubro/2026 e calcula diferenças para o Brasil.

Depois de colar as consultas, selecione **Fechar e Aplicar**. Configure data_referencia como Data, ano/mes_numero como Número inteiro e as taxas como Número decimal.

## Medidas e visuais

Use Medidas_DAX.dax como referência para criar as medidas. O arquivo pressupõe os nomes de tabelas Brasil_PMC e UF_PMC_Out2026.

Sugestão de páginas:

- **Visão Brasil:** cartões M/M-1, M/M-12, acumulado no ano e acumulado em 12 meses; linhas mensais para M/M-1 e M/M-12.
- **Comparativo regional:** barras horizontais com M/M-1 e M/M-12 por UF; tabela com acumulado no ano e acumulado em 12 meses; destaque para o Ceará.

Aplique tema_pmc.json em **Exibir > Temas > Procurar temas**.

## Checagens antes de publicar o PBIX

- A série nacional deve apresentar uma observação por mês no período consultado.
- A tabela regional deve conter 27 UFs distintas.
- Para outubro/2026, o Brasil deve apresentar +0,1% M/M-1, +1,7% M/M-12, +1,7% acumulado no ano e +1,7% em 12 meses.
- O Ceará deve apresentar +0,2% M/M-1, -0,7% M/M-12, +3,0% acumulado no ano e +3,2% em 12 meses.
- Confira os resultados com a publicação oficial do IBGE indicada em sources/NOTAS_DA_FONTE.md.

As consultas estão parametrizadas para o snapshot de outubro/2026. Ao atualizar, altere PeriodoFinal e Periodo somente após confirmar que o novo mês foi publicado no SIDRA.

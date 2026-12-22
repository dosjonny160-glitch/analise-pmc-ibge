# 03. Metodologia

## 1. Desenho analítico
O projeto segue um fluxo de trabalho dividido em cinco etapas:
1. Identificação da fonte estatística e seleção dos indicadores.
2. Coleta e organização da série mensal nacional e do recorte estadual.
3. Padronização dos campos e cálculo de métricas derivadas.
4. Validação da integridade e comparação com os totais publicados.
5. Construção dos produtos de análise em Excel e preparação do modelo Power BI.

## 2. Fonte e seleção
**Pesquisa:** Pesquisa Mensal de Comércio (PMC), IBGE.  
**Sistema:** SIDRA.  
**Tabela:** 8880.  
**Segmento:** varejo restrito.  
**Indicador:** índice de volume de vendas.

A série nacional utiliza as variáveis 11708 e 11709 para o período de janeiro/2021 a outubro/2026. O recorte de outubro/2026 para Brasil e UFs utiliza as variáveis 11708, 11709, 11710 e 11711.

Referências detalhadas e observações sobre a procedência do snapshot estão em [NOTAS_DA_FONTE.md](../sources/NOTAS_DA_FONTE.md).

## 3. Granularidade e chaves

### Série nacional
A unidade de observação é um mês de referência para o território Brasil. A chave lógica é data_referencia, que deve ser única.

Campos principais:
- data_referencia: primeiro dia do mês de referência, em ISO 8601.
- ano, mes_numero, mes e mes_ano: atributos de calendário.
- variacao_mensal_ajustada_pct: taxa M/M-1 com ajuste sazonal.
- variacao_interanual_pct: taxa M/M-12.

### Recorte estadual
A unidade de observação é uma UF no mês de outubro/2026. A chave lógica é uf + data_referencia.

Campos principais:
- uf: sigla oficial da Unidade da Federação.
- unidade_federativa: nome da UF.
- Quatro indicadores oficiais e duas diferenças em relação ao Brasil.
- Rankings próprios para M/M-1 e M/M-12.

## 4. Padronização
- Datas armazenadas como YYYY-MM-DD, usando o primeiro dia do mês como identificador do período.
- Taxas armazenadas como valores numéricos em percentual; 1.7 representa 1,7%.
- Diferenças entre taxas armazenadas em pontos percentuais.
- Siglas de UFs padronizadas segundo a identificação oficial.
- Arquivos CSV exportados em UTF-8 com BOM para compatibilidade com aplicações de planilha.

## 5. Métricas derivadas

### Diferença em relação ao Brasil
Para cada indicador comparável:

**diferenca_pp = taxa_uf − taxa_brasil**

O cálculo é aplicado às métricas mensal ajustada e interanual no arquivo regional.

### Ranking
As posições são calculadas em ordem decrescente da taxa correspondente. Em caso de empate, a sigla da UF é utilizada como critério secundário determinístico. O ranking é ordinal e não mede tamanho de mercado ou nível absoluto do índice.

### Resumo anual
O arquivo resumo_anual.csv contém estatísticas descritivas calculadas a partir das taxas mensais nacionais:
- média aritmética das taxas mensais M/M-1;
- média aritmética das taxas M/M-12;
- quantidade de meses com alta, queda ou estabilidade;
- melhor e pior mês segundo a taxa M/M-1;
- número de meses observados e identificação de período completo ou parcial.

Essas médias não são indicadores oficiais de crescimento acumulado. O acumulado oficial é mantido separadamente conforme a divulgação do IBGE.

## 6. Controles de qualidade
O script scripts/validar_dados.py verifica:
- completude do período nacional;
- unicidade e ordenação das datas;
- valores numéricos finitos;
- cobertura das 27 UFs;
- consistência das diferenças em pontos percentuais;
- integridade dos rankings;
- totais de controle do Brasil e do Ceará em outubro/2026;
- identificação de 2026 como período parcial no resumo anual.

Os testes unitários cobrem funções de parsing e construção de URLs, sem depender de acesso à internet.

## 7. Reprodutibilidade
Para reproduzir os controles:

\`\`\`bash
python -m unittest discover -s tests -v
python scripts/validar_dados.py
\`\`\`

Para atualizar pela API oficial:

\`\`\`bash
python scripts/extrair_sidra.py --inicio 202101 --fim 202610
python scripts/recalcular_indicadores.py
python scripts/validar_dados.py
\`\`\`

A data final deve corresponder a um mês já publicado pelo IBGE. Após qualquer atualização, revise o snapshot, os controles de referência, os gráficos e a documentação antes de substituir a versão disponível.

## 8. Regras de interpretação
- Não atribuir causalidade às variações observadas.
- Não interpretar taxas como nível de vendas ou faturamento em reais.
- Não comparar diretamente taxas de bases distintas.
- Não extrapolar o recorte de outubro/2026 para tendências estaduais de longo prazo.
- Considerar revisões futuras das séries conjunturais.

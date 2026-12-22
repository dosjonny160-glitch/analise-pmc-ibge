# 02. Escopo, conceitos e regras de negócio

## 1. Delimitação da análise

| Dimensão | Definição |
|---|---|
| Pesquisa | Pesquisa Mensal de Comércio (PMC) |
| Instituição | Instituto Brasileiro de Geografia e Estatística (IBGE) |
| Segmento | Comércio varejista — varejo restrito |
| Indicador | Índice de volume de vendas |
| Fonte tabular | SIDRA, tabela 8880 |
| Série temporal nacional | Janeiro/2021 a outubro/2026 |
| Quantidade de observações nacionais | 70 meses |
| Recorte geográfico | Brasil e 27 Unidades da Federação |
| Data do recorte estadual | Outubro/2026 |

A série histórica nacional e o recorte estadual possuem granularidades diferentes. A primeira contém observações mensais para o Brasil; a segunda representa as 27 UFs em um único mês de referência. Não se deve tratar o corte regional como uma série histórica por estado.

## 2. Definição do indicador
O volume de vendas representa a evolução do volume comercializado segundo a metodologia da PMC. Não equivale à receita nominal, faturamento monetário, lucro, quantidade de empresas ou participação de mercado.

| Código SIDRA | Indicador | Base de comparação |
|---|---|---|
| 11708 | Variação M/M-1 com ajuste sazonal | Mês imediatamente anterior |
| 11709 | Variação M/M-12 | Mesmo mês do ano anterior |
| 11710 | Variação acumulada no ano | Janeiro até o mês de referência contra o mesmo intervalo do ano anterior |
| 11711 | Variação acumulada em 12 meses | Últimos 12 meses contra os 12 meses imediatamente anteriores |

Os códigos utilizados devem ser conferidos na tabela 8880 e na documentação da API do SIDRA antes de qualquer atualização.

## 3. Regras de comparação

### Regra 1 — Comparações equivalentes
Uma diferença entre UF e Brasil só é calculada quando as duas taxas pertencem ao mesmo indicador e ao mesmo período de referência.

**Diferença em p.p. = taxa da UF − taxa do Brasil**

A diferença é expressa em pontos percentuais (p.p.), não em percentual relativo.

### Regra 2 — Ranking
Os rankings estaduais ordenam as UFs da maior para a menor taxa do indicador selecionado. O ranking é específico do mês e da métrica. Uma posição melhor em M/M-1 não implica, necessariamente, posição melhor em M/M-12 ou nos acumulados.

### Regra 3 — Sinais das taxas
- Taxa positiva: crescimento em relação à base especificada.
- Taxa negativa: retração em relação à base especificada.
- Taxa igual a zero: estabilidade, considerando o valor publicado e seu arredondamento.

O sinal deve ser interpretado sempre em conjunto com a base temporal.

### Regra 4 — Ajuste sazonal
A comparação M/M-1 utiliza a série com ajuste sazonal. A comparação M/M-12 é uma comparação interanual e não deve ser confundida com a taxa mensal ajustada.

### Regra 5 — Indicadores acumulados
Os acumulados no ano e em 12 meses são indicadores divulgados pelo IBGE. Não devem ser reconstruídos pela soma ou multiplicação simples das taxas M/M-1, nem pela média das taxas mensais.

### Regra 6 — Período parcial
O ano de 2026 contém dados até outubro no snapshot. Qualquer resumo anual de 2026 deve ser identificado como parcial e não comparado diretamente com anos completos sem ressalva.

## 4. Limites do universo
A PMC observa empresas comerciais que atendem aos critérios de seleção e enquadramento definidos pelo IBGE. Seus resultados não devem ser generalizados automaticamente para todo estabelecimento comercial, comércio informal ou atividade econômica fora do âmbito da pesquisa.

## 5. Decisões de apresentação
- Utilizar o termo **volume de vendas** em títulos, cartões e conclusões.
- Exibir o mês de referência junto aos indicadores.
- Identificar explicitamente a base da comparação.
- Manter taxas em percentual (%) e diferenças entre taxas em pontos percentuais (p.p.).
- Sinalizar o ano de 2026 como parcial.
- Apresentar a fonte e a data de referência junto aos resultados.

# Análise do comércio varejista brasileiro | PMC — IBGE

> Projeto de portfólio em análise de dados com foco na evolução do volume de vendas do comércio varejista, utilizando dados da Pesquisa Mensal de Comércio (PMC), do IBGE.

**Período analisado:** janeiro/2021 a outubro/2026  
**Recorte geográfico:** Brasil e 27 Unidades da Federação  
**Ferramentas:** Excel, Power BI, Power Query (M), DAX e Python  
**Fonte estatística:** IBGE — SIDRA, tabela 8880

---

## Visão geral

Este projeto investiga o comportamento do volume de vendas do comércio varejista brasileiro. A análise combina uma série mensal nacional, usada para observar a evolução ao longo do tempo, com um recorte transversal das 27 Unidades da Federação para outubro de 2026.

O trabalho foi estruturado para responder a perguntas de negócio, documentar a origem dos dados, explicitar as regras de cálculo e permitir a reprodução das etapas de preparação e validação.

**Importante:** o indicador utilizado é o **volume de vendas**, não faturamento em reais nem receita nominal. As variações percentuais representam mudanças do índice de volume nas bases de comparação divulgadas pelo IBGE.

## Objetivo

Avaliar a dinâmica recente do comércio varejista brasileiro e identificar diferenças entre o resultado nacional e o desempenho das Unidades da Federação, com atenção especial ao Ceará.

### Perguntas de análise

1. Qual foi a evolução mensal do volume de vendas no Brasil entre janeiro de 2021 e outubro de 2026?
2. Como o resultado de outubro de 2026 se comportou nas comparações mensal, interanual e acumuladas?
3. Como as taxas das Unidades da Federação se distribuíram no período de referência?
4. Em quais indicadores o Ceará ficou acima ou abaixo da média nacional?
5. Quais ressalvas metodológicas devem ser consideradas antes de interpretar os resultados?

## Escopo e recortes

| Dimensão | Definição |
|---|---|
| Pesquisa | Pesquisa Mensal de Comércio (PMC) |
| Segmento | Comércio varejista — varejo restrito |
| Indicador | Índice de volume de vendas |
| Tabela SIDRA | 8880 |
| Série nacional | Jan/2021 a out/2026 (70 observações) |
| Recorte estadual | Out/2026 (27 UFs) |
| Última referência do snapshot | Outubro/2026 |
| Data de registro do snapshot | 22/12/2026 |

A comparação estadual é uma fotografia de outubro de 2026. Ela não deve ser interpretada como série histórica regional ou como medida de desempenho estrutural das economias estaduais.

## Principais resultados — outubro de 2026

### Brasil

| Indicador | Resultado | Base de comparação |
|---|---:|---|
| Variação M/M-1 com ajuste sazonal | **+0,1%** | Set/2026 |
| Variação M/M-12 | **+1,7%** | Out/2025 |
| Acumulado no ano | **+1,7%** | Jan–out/2025 |
| Acumulado em 12 meses | **+1,7%** | Nov/2025–out/2026 vs. 12 meses anteriores |

### Distribuição entre as UFs

- **M/M-1 ajustada:** 13 UFs registraram alta e 14 tiveram queda. A maior taxa foi a do Amapá (+5,7%) e a menor, a de Rondônia (-9,6%).
- **M/M-12:** 17 UFs apresentaram crescimento e 10 registraram retração. Acre (+11,8%) e Espírito Santo (+11,2%) tiveram as maiores taxas.
- A amplitude entre a maior e a menor taxa M/M-1 foi de **15,3 pontos percentuais**. Essa diferença compara taxas de variação; não representa diferença de volume ou participação de mercado.

### Destaque — Ceará

| Indicador | Ceará | Brasil | Diferença Ceará–Brasil |
|---|---:|---:|---:|
| M/M-1 com ajuste sazonal | +0,2% | +0,1% | +0,1 p.p. |
| M/M-12 | -0,7% | +1,7% | -2,4 p.p. |
| Acumulado no ano | +3,0% | +1,7% | +1,3 p.p. |
| Acumulado em 12 meses | +3,2% | +1,7% | +1,5 p.p. |

A leitura conjunta mostra que a alta na comparação mensal não se repetiu na comparação interanual. Os acumulados do ano e de 12 meses permaneceram positivos e acima dos valores nacionais.

## Indicadores e regras de interpretação

| Indicador | Definição | Uso analítico |
|---|---|---|
| M/M-1 com ajuste sazonal | Variação frente ao mês imediatamente anterior, com ajuste sazonal | Leitura de curto prazo |
| M/M-12 | Variação frente ao mesmo mês do ano anterior | Comparação interanual |
| Acumulado no ano | Variação de janeiro até o mês de referência frente ao mesmo intervalo do ano anterior | Desempenho no ano corrente |
| Acumulado em 12 meses | Variação dos últimos 12 meses frente aos 12 meses imediatamente anteriores | Tendência em janela móvel |
| Diferença em p.p. | Taxa da UF menos taxa do Brasil na mesma base | Distância em relação ao resultado nacional |

As quatro taxas oficiais não são intercambiáveis. Não se deve somar ou multiplicar mecanicamente as variações mensais para reconstruir os acumulados oficiais.

## Fonte e procedência

A fonte estatística primária é a **Pesquisa Mensal de Comércio (PMC), do IBGE**, consultada na tabela 8880 do SIDRA.

- [Página da Pesquisa Mensal de Comércio — IBGE](https://www.ibge.gov.br/estatisticas/economicas/comercio/9227-pesquisa-mensal-de-comercio.html)
- [SIDRA — tabela 8880](https://sidra.ibge.gov.br/tabela/8880)
- [API oficial do SIDRA](https://apisidra.ibge.gov.br/)
- [Caderno de indicadores da PMC — outubro/2026](https://ftp.ibge.gov.br/Comercio_e_Servicos/Pesquisa_Mensal_de_Comercio/Fasciculo_Indicadores_IBGE/pmc_202610caderno.pdf)

A série mensal nacional de 70 observações foi inicialmente compilada por meio de uma interface auxiliar que apresenta dados do SIDRA. Essa procedência está identificada nos próprios registros e em `sources/NOTAS_DA_FONTE.md`. Os indicadores nacionais e estaduais de outubro de 2026 foram conferidos com o caderno oficial do IBGE. O projeto inclui um script para consulta direta à API oficial do SIDRA.

## Estrutura do repositório

```text
.
├── README.md
├── docs/
│   ├── 01_visao_geral.md
│   ├── 02_escopo_e_regras.md
│   ├── 03_metodologia.md
│   ├── 04_dicionario_de_dados.md
│   ├── 05_resultados_e_insights.md
│   ├── 06_qualidade_e_validacao.md
│   └── 07_modelo_power_bi.md
├── data/
│   ├── metadata/
│   └── processed/
├── excel/
├── powerbi/
├── scripts/
├── tests/
├── sources/
└── .github/workflows/
```

O pacote de trabalho que acompanha esta documentação contém planilha, bases tratadas, scripts, consultas Power Query, medidas DAX e documentação técnica.

## Como reproduzir

Requisitos: Python 3.10 ou superior. Os scripts de extração, recálculo e validação utilizam a biblioteca padrão do Python.

```bash
# Executar os testes automatizados
python -m unittest discover -s tests -v

# Validar os arquivos processados
python scripts/validar_dados.py

# Consultar a API oficial do SIDRA
python scripts/extrair_sidra.py --inicio 202101 --fim 202610

# Recalcular estatísticas descritivas e validar novamente
python scripts/recalcular_indicadores.py
python scripts/validar_dados.py
```

Após uma nova extração, revise o período de referência, os arquivos gerados, os totais de controle e as comparações com a publicação oficial. Não atualize apenas o título ou a data do relatório.

## Limitações

1. O recorte por UF está limitado a outubro de 2026; não permite inferir tendências estaduais persistentes.
2. A série mensal nacional registra a procedência auxiliar da consulta histórica. Para atualização reprodutível, utilize o script que consulta diretamente a API do SIDRA e confira os resultados.
3. A PMC segue o universo e os critérios definidos pelo IBGE; não representa todo o comércio informal nem todos os estabelecimentos comerciais.
4. O volume de vendas não equivale à receita nominal ou ao faturamento em reais.
5. Séries conjunturais podem ser revisadas pelo IBGE. Atualizações devem registrar data de extração e revisão de consistência.
6. Os arquivos Power Query e DAX são insumos para a montagem do modelo. Um arquivo `.pbix` só deve ser considerado concluído depois de criado e validado no Power BI Desktop.

## Próximas evoluções

- Expandir o recorte estadual para uma série histórica mensal comparável.
- Incorporar uma análise por atividade do comércio, respeitando a classificação e as quebras de série do IBGE.
- Criar e validar o arquivo final do Power BI Desktop.
- Automatizar a atualização periódica e o versionamento dos dados.
- Ampliar os testes de consistência entre API, arquivos tratados e publicação oficial.

## Licença e atribuição

O código e os materiais originais deste projeto são distribuídos sob a licença MIT. Os dados estatísticos são de responsabilidade do IBGE e devem ser atribuídos à fonte original, observadas as condições de uso aplicáveis.

---

**Projeto independente de portfólio | Análise de Dados | Brasil**

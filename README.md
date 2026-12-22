# Análise do Comércio Varejista Brasileiro — PMC/IBGE

**Projeto de análise de dados | Brasil | Snapshot: outubro de 2026**

[![Validação de dados](https://github.com/dosjonny160-glitch/analise-pmc-ibge/actions/workflows/validacao.yml/badge.svg)](https://github.com/dosjonny160-glitch/analise-pmc-ibge/actions/workflows/validacao.yml)

Análise exploratória do **volume de vendas do comércio varejista (varejo restrito)**, com base na Pesquisa Mensal de Comércio (PMC), produzida pelo Instituto Brasileiro de Geografia e Estatística (IBGE). O projeto combina uma série mensal nacional, um retrato das 27 Unidades da Federação em outubro de 2026 e documentação para reprodução das etapas de coleta, preparação e validação.

| Característica | Escopo |
|---|---|
| Pesquisa | Pesquisa Mensal de Comércio (PMC) |
| Fonte de dados | IBGE / SIDRA — tabela 8880 |
| Indicador | Índice de volume de vendas — varejo restrito |
| Série nacional | Janeiro/2021 a outubro/2026 (70 observações) |
| Recorte estadual | Outubro/2026 (27 UFs) |
| Ferramentas | Python, Excel, Power BI, Power Query (M) e DAX |
| Última referência do snapshot | Outubro/2026 |

> **Conceito importante:** volume de vendas não é receita nominal nem faturamento em reais. As taxas apresentadas representam variações do índice de volume, nas bases de comparação definidas pelo IBGE.

---

## 1. Objetivo

Avaliar a evolução recente do volume de vendas do comércio varejista no Brasil e identificar diferenças entre o resultado nacional e o desempenho das Unidades da Federação, com destaque para o Ceará.

### Perguntas analíticas

1. Como o volume de vendas no Brasil evoluiu entre janeiro de 2021 e outubro de 2026?
2. Qual foi o comportamento nacional nas comparações mensal, interanual e acumuladas em outubro de 2026?
3. Como as variações se distribuíram entre as 27 UFs?
4. Em quais indicadores o Ceará ficou acima ou abaixo do resultado nacional?
5. Quais limites metodológicos devem ser considerados na interpretação dos indicadores?

## 2. Principais resultados — outubro de 2026

### Brasil

| Indicador | Resultado | Base de comparação |
|---|---:|---|
| Variação M/M-1 com ajuste sazonal | **+0,1%** | Setembro/2026 |
| Variação M/M-12 | **+1,7%** | Outubro/2025 |
| Acumulado no ano | **+1,7%** | Janeiro–outubro/2025 |
| Acumulado em 12 meses | **+1,7%** | 12 meses anteriores |

### Distribuição das UFs

- **M/M-1 ajustada:** 13 UFs registraram alta e 14 tiveram queda. A maior taxa foi observada no Amapá (+5,7%) e a menor em Rondônia (-9,6%).
- **M/M-12:** 17 UFs apresentaram crescimento e 10 registraram retração. Acre (+11,8%) e Espírito Santo (+11,2%) tiveram as maiores taxas.
- A amplitude entre a maior e a menor taxa M/M-1 foi de **15,3 pontos percentuais**. Essa amplitude compara taxas, não níveis absolutos de vendas.

### Destaque: Ceará

| Indicador | Ceará | Brasil | Diferença Ceará–Brasil |
|---|---:|---:|---:|
| M/M-1 com ajuste sazonal | +0,2% | +0,1% | +0,1 p.p. |
| M/M-12 | -0,7% | +1,7% | -2,4 p.p. |
| Acumulado no ano | +3,0% | +1,7% | +1,3 p.p. |
| Acumulado em 12 meses | +3,2% | +1,7% | +1,5 p.p. |

O Ceará apresentou alta na comparação mensal, mas retração frente a outubro de 2025. Nos acumulados do ano e de 12 meses, o resultado estadual ficou acima do nacional. A leitura conjunta das métricas evita conclusões baseadas em uma única taxa.

## Materiais de entrega

- [Planilha de análise em Excel](excel/Analise_PMC_IBGE.xlsx) — dashboard, abas de apoio e tabelas utilizadas no estudo.
- [Prévia do dashboard](excel/dashboard_preview.jpg) — imagem para visualização rápida da página inicial da planilha.

![Prévia do dashboard da PMC](excel/dashboard_preview.jpg)

## 3. Indicadores e definições

| Indicador | Definição | Leitura |
|---|---|---|
| M/M-1 com ajuste sazonal | Variação frente ao mês anterior, com ajuste sazonal | Dinâmica de curto prazo |
| M/M-12 | Variação frente ao mesmo mês do ano anterior | Comparação interanual |
| Acumulado no ano | Janeiro até o mês de referência contra o mesmo intervalo do ano anterior | Desempenho no ano |
| Acumulado em 12 meses | Últimos 12 meses contra os 12 meses imediatamente anteriores | Tendência em janela móvel |
| Diferença em p.p. | Taxa da UF menos taxa do Brasil, na mesma base | Distância em relação ao resultado nacional |

Os quatro indicadores oficiais não são intercambiáveis. Os acumulados divulgados pelo IBGE não devem ser reconstruídos pela soma ou multiplicação simples das variações mensais.

## 4. Fonte e procedência

A fonte estatística primária é a Pesquisa Mensal de Comércio (PMC), do IBGE, consultada na tabela 8880 do SIDRA.

- [IBGE — Pesquisa Mensal de Comércio](https://www.ibge.gov.br/estatisticas/economicas/comercio/9227-pesquisa-mensal-de-comercio.html)
- [SIDRA — tabela 8880](https://sidra.ibge.gov.br/tabela/8880)
- [API oficial do SIDRA](https://apisidra.ibge.gov.br/)
- [Caderno de indicadores da PMC — outubro/2026](https://ftp.ibge.gov.br/Comercio_e_Servicos/Pesquisa_Mensal_de_Comercio/Fasciculo_Indicadores_IBGE/pmc_202610caderno.pdf)

A série nacional, os indicadores nacionais e o recorte das 27 UFs são atualizados pelo script `scripts/extrair_sidra.py`, que consulta diretamente a API oficial do SIDRA (tabela 8880). O workflow `atualizar-dados-sidra.yml` executa a coleta, recalcula o resumo anual, valida o snapshot e regenera a planilha Excel e a prévia visual. A primeira referência publicada permanece outubro/2026, conforme o último período fechado configurado para este snapshot.

## 5. Estrutura do repositório

```text
analise-pmc-ibge/
├── .github/
│   └── workflows/
│       └── validacao.yml
├── data/
│   ├── metadata/
│   │   └── dicionario_dados.csv
│   └── processed/
│       ├── README.md
│       ├── indicadores_brasil_outubro_2026.csv
│       ├── pmc_brasil_mensal_2021_2026.csv
│       ├── pmc_ufs_outubro_2026.csv
│       └── resumo_anual.csv
├── docs/
│   ├── 01_visao_geral.md
│   ├── 02_escopo_e_regras.md
│   ├── 03_metodologia.md
│   ├── 04_dicionario_de_dados.md
│   ├── 05_resultados_e_insights.md
│   ├── 06_qualidade_e_validacao.md
│   └── 07_modelo_power_bi.md
├── powerbi/
│   ├── Brasil_PMC.m
│   ├── Medidas_DAX.dax
│   ├── README_PowerBI.md
│   ├── UF_PMC_Out2026.m
│   ├── fnSIDRA.m
│   └── tema_pmc.json
├── scripts/
│   ├── extrair_sidra.py
│   ├── recalcular_indicadores.py
│   └── validar_dados.py
├── sources/
│   └── NOTAS_DA_FONTE.md
├── tests/
│   └── test_extrair_sidra.py
├── .gitignore
├── CHANGELOG.md
├── CITATION.cff
├── CONTRIBUTING.md
├── LICENSE
└── README.md
```

## 6. Documentação

| Documento | Conteúdo |
|---|---|
| [Visão geral](docs/01_visao_geral.md) | Contexto, objetivos, público e entregáveis |
| [Escopo e regras](docs/02_escopo_e_regras.md) | Conceitos, limites e regras de comparação |
| [Metodologia](docs/03_metodologia.md) | Fonte, granularidade, preparação e métricas derivadas |
| [Dicionário de dados](docs/04_dicionario_de_dados.md) | Campos, tipos, unidades e chaves |
| [Resultados e insights](docs/05_resultados_e_insights.md) | Leitura dos indicadores nacionais e estaduais |
| [Qualidade e validação](docs/06_qualidade_e_validacao.md) | Controles automatizados e totais de referência |
| [Modelo Power BI](docs/07_modelo_power_bi.md) | Consultas, tipos, páginas e validações |
| [Configuração do GitHub](docs/08_configuracao_github.md) | Descrição curta, website, tópicos e apresentação do repositório |
| [Notas de fonte](sources/NOTAS_DA_FONTE.md) | Procedência, códigos SIDRA e limitações |
| [Dados processados](data/processed/README.md) | Granularidade e conteúdo dos CSVs |
| [Contribuição](CONTRIBUTING.md) | Padrões para manutenção e atualização |
| [Histórico](CHANGELOG.md) | Alterações relevantes do projeto |

## 7. Como reproduzir

### Requisitos

- Python 3.10 ou superior.
- Conexão com a internet apenas para a etapa de consulta à API do SIDRA.
- Power BI Desktop para montar o relatório a partir dos arquivos M e DAX.

Os scripts Python utilizam a biblioteca padrão e não exigem instalação de pacotes externos.

### Validar o snapshot

Execute na raiz do repositório:

```bash
python -m unittest discover -s tests -v
python scripts/validar_dados.py
```

### Atualizar os dados via API oficial

```bash
python scripts/extrair_sidra.py --inicio 202101 --fim 202610
python scripts/recalcular_indicadores.py
python scripts/validar_dados.py
```

O script de extração está configurado para o snapshot de outubro/2026. Uma atualização para outro mês exige também a revisão dos nomes dos arquivos, dos totais de controle, da documentação e dos visuais. Não publique uma atualização parcial como se fosse um snapshot integralmente validado.

### Montar o modelo no Power BI

Consulte [README_PowerBI.md](powerbi/README_PowerBI.md). O repositório contém consultas Power Query, medidas DAX e tema visual para apoiar a montagem.

**Status do Power BI:** o arquivo binário `.pbix` não está incluído. O relatório só deve ser considerado concluído após montagem, atualização e validação no Power BI Desktop.

## 8. Qualidade e limitações

- A base nacional contém 70 observações mensais, de janeiro/2021 a outubro/2026.
- O recorte estadual contempla 27 UFs somente em outubro/2026; não é uma série histórica regional.
- A PMC segue o universo e os critérios definidos pelo IBGE e não representa todo o comércio informal nem todos os estabelecimentos comerciais.
- O volume de vendas não equivale à receita nominal ou ao faturamento em reais.
- As séries conjunturais podem ser revisadas pelo IBGE.
- A validação automatizada verifica integridade interna e aderência aos totais de controle do snapshot; não substitui a conferência com a publicação original.
- A série histórica nacional registra procedência auxiliar da consulta inicial, conforme documentado nos próprios dados e nas notas de fonte.

## 9. Próximas evoluções

- Ampliar a análise estadual para uma série histórica mensal comparável.
- Incluir recortes por atividade do comércio, respeitando a classificação e eventuais quebras de série.
- Montar e validar o arquivo final do Power BI Desktop.
- Automatizar atualização, versionamento e registro de novas extrações.
- Ampliar os testes de consistência entre API, arquivos tratados e publicação oficial.

## 10. Licença e atribuição

O código e os materiais originais deste repositório são distribuídos sob a licença MIT. Os dados estatísticos são de responsabilidade do IBGE e devem ser atribuídos à fonte original, observadas as condições de uso aplicáveis.

---

**Projeto independente de portfólio | Análise de Dados | Dados públicos**


## Atualização automatizada via API oficial

A base é regenerada com a API oficial do SIDRA, sem uso de espelhos de dados. O workflow verifica a cobertura nacional e estadual, compara os indicadores do snapshot com os controles oficiais e publica CSVs, planilha Excel e prévia visual somente após a validação.

# 06. Qualidade e validação dos dados

## 1. Objetivo
Estabelecer controles mínimos para que os dados usados na análise estejam completos, consistentes com o período documentado e alinhados às regras de cálculo descritas no projeto.

## 2. Verificações automatizadas

O script scripts/validar_dados.py aplica os controles abaixo:

| Dimensão | Controle | Critério esperado |
|---|---|---|
| Completude temporal | Quantidade de registros nacionais | 70 meses |
| Unicidade | Duplicidade de data de referência | Nenhuma duplicidade |
| Ordenação | Ordem cronológica da série | Crescente |
| Domínio | Taxas numéricas e finitas | Sem NaN ou infinito |
| Cobertura regional | Quantidade de UFs | 27 |
| Chave regional | Siglas duplicadas | Nenhuma duplicidade |
| Diferenças | Taxa da UF menos taxa do Brasil | Consistência em p.p. |
| Ranking | Posições estaduais | 1 a 27, sem repetição |
| Referência | Mês de corte da base estadual | Outubro/2026 |
| Indicadores | Valores de controle do Brasil | Compatíveis com o caderno de outubro/2026 |
| Ceará | Taxas e posição do estado | Compatíveis com a publicação de referência |
| Resumo anual | 2026 | 10 meses e período parcial |

Os testes unitários em tests/test_extrair_sidra.py verificam parsing, conversões e construção de URLs sem depender de chamadas externas.

## 3. Totais de controle do snapshot

### Brasil — outubro/2026

| Indicador | Valor de referência |
|---|---:|
| M/M-1 com ajuste sazonal | +0,1% |
| M/M-12 | +1,7% |
| Acumulado no ano | +1,7% |
| Acumulado em 12 meses | +1,7% |

### Ceará — outubro/2026

| Indicador | Valor de referência |
|---|---:|
| M/M-1 com ajuste sazonal | +0,2% |
| M/M-12 | -0,7% |
| Ranking M/M-1 | 13º |

### Distribuição estadual
- M/M-1: 13 altas e 14 quedas.
- M/M-12: 17 altas e 10 quedas.

## 4. Como executar os controles

Na raiz do repositório:

\`\`\`bash
python -m unittest discover -s tests -v
python scripts/validar_dados.py
\`\`\`

O workflow em .github/workflows/validacao.yml executa os testes e o validador em pushes e pull requests.

## 5. Interpretação do resultado dos testes
A validação confirma integridade interna, cobertura e aderência aos totais de controle codificados para o snapshot. Ela não substitui:
- a conferência com a tabela ou publicação oficial;
- a avaliação de mudanças metodológicas;
- a verificação de revisões nas séries;
- a análise crítica das definições estatísticas.

## 6. Procedimento para atualização
Quando novos meses forem publicados:
1. Consultar a API oficial do SIDRA.
2. Atualizar os CSVs com o script de extração.
3. Recalcular o resumo anual.
4. Atualizar os controles de referência no validador.
5. Atualizar período, data de extração e procedência na documentação.
6. Conferir os indicadores com a publicação oficial do IBGE.
7. Executar testes e validação.
8. Atualizar Excel e arquivos de apoio do Power BI.
9. Registrar a alteração no histórico do projeto.

Não atualize somente a data exibida no dashboard. Um novo snapshot deve ser validado como um conjunto coerente.

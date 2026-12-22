# 08. Configuração de apresentação do repositório

Este documento reúne os metadados recomendados para a área **About** do GitHub e orientações para manter a página inicial objetiva e consistente com o conteúdo técnico.

## Descrição curta (About)

> Análise do volume de vendas do comércio varejista brasileiro com dados da PMC/IBGE, série histórica nacional, comparação entre UFs e validação em Python.

## Website

Utilize o endereço da tabela SIDRA como referência pública da pesquisa:

https://sidra.ibge.gov.br/tabela/8880

## Tópicos recomendados

Adicione os tópicos abaixo à seção **About → Topics** do repositório:

- `ibge`
- `sidra`
- `pmc`
- `analise-de-dados`
- `data-analysis`
- `python`
- `excel`
- `power-bi`
- `comercio-varejista`
- `dados-publicos`
- `data-visualization`

## Configuração sugerida

| Campo | Valor |
|---|---|
| Nome do repositório | `analise-pmc-ibge` |
| Visibilidade | Public |
| Descrição | Texto indicado acima |
| Website | URL da tabela 8880 do SIDRA |
| README | Habilitado na página inicial |
| Issues | Habilitadas para registrar melhorias e problemas |
| Discussions | Opcional; útil se o projeto passar a receber contribuições |

## Apresentação e manutenção

- Mantenha o README como página de entrada e evite repetir toda a metodologia nele.
- Use os documentos numerados em `docs/` para aprofundar cada assunto.
- Atualize o snapshot, o dicionário de dados, as conclusões e os controles de qualidade em conjunto.
- Não apresente arquivos-fonte M/DAX como se fossem um relatório PBIX concluído.
- Não apresente uma série estadual de um único mês como histórico regional.
- Ao publicar uma nova versão, registre o período de referência e a data de extração.

## Nota sobre configurações do GitHub

Os campos **About**, Website e Topics são metadados da página do repositório, separados dos arquivos versionados. Eles devem ser aplicados na interface do GitHub em **Edit repository details**. O conteúdo deste documento fornece os valores recomendados para esses campos.

# Como contribuir

Contribuições para melhoria da documentação, correção de código e ampliação da análise são bem-vindas.

## Antes de propor alterações
1. Consulte a metodologia em docs/03_metodologia.md.
2. Verifique as definições do dicionário de dados.
3. Confirme se a fonte proposta é oficial e compatível com a PMC.
4. Preserve a distinção entre volume de vendas e receita nominal.
5. Não misture indicadores com bases de comparação diferentes.

## Alterações nos dados
Toda atualização de dados deve:
- registrar o mês de referência e a data de extração;
- manter a URL da fonte estatística;
- preservar as unidades e os nomes de campos definidos;
- atualizar os totais de controle quando houver novo período;
- recalcular tabelas derivadas;
- executar testes e validação;
- atualizar a documentação e o dashboard na mesma alteração.

Não substitua dados publicados por valores estimados sem identificação explícita.

## Verificações locais

\`\`\`bash
python -m unittest discover -s tests -v
python scripts/validar_dados.py
\`\`\`

## Pull requests
Descreva:
- o problema que a alteração resolve;
- os arquivos e indicadores afetados;
- a origem dos dados, quando aplicável;
- os testes executados;
- eventuais limitações ou mudanças metodológicas.

Mantenha as alterações pequenas e rastreáveis. Não inclua credenciais, tokens, dados pessoais ou arquivos temporários.

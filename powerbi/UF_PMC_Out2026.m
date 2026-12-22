let
    // Retrato regional da PMC no último mês do snapshot: outubro/2026.
    // Todas as variáveis vêm da tabela 8880, categoria 56734 (volume de vendas).
    Periodo = "202610",

    ObterVariavel = (codigo as text, nomeColuna as text) as table =>
        let
            Url = "https://apisidra.ibge.gov.br/values/t/8880/n3/all/v/" & codigo & "/p/" & Periodo & "/c11046/56734",
            Fonte = fnSIDRA(Url),
            Selecionado = Table.SelectColumns(Fonte, {"Unidade da Federação", "Valor"}),
            Renomeado = Table.RenameColumns(Selecionado, {{"Valor", nomeColuna}}),
            Numerico = Table.TransformColumns(Renomeado, {{nomeColuna, each Number.FromText(Text.Replace(Text.From(_), ",", "."), "en-US"), type number}})
        in
            Numerico,

    M1 = ObterVariavel("11708", "variacao_mensal_ajustada_pct"),
    M12 = ObterVariavel("11709", "variacao_interanual_pct"),
    Ano = ObterVariavel("11710", "variacao_acumulada_ano_pct"),
    DozeMeses = ObterVariavel("11711", "variacao_ultimos_12_meses_pct"),

    J12 = Table.NestedJoin(M1, {"Unidade da Federação"}, M12, {"Unidade da Federação"}, "M12", JoinKind.LeftOuter),
    E12 = Table.ExpandTableColumn(J12, "M12", {"variacao_interanual_pct"}, {"variacao_interanual_pct"}),
    JAno = Table.NestedJoin(E12, {"Unidade da Federação"}, Ano, {"Unidade da Federação"}, "Ano", JoinKind.LeftOuter),
    EAno = Table.ExpandTableColumn(JAno, "Ano", {"variacao_acumulada_ano_pct"}, {"variacao_acumulada_ano_pct"}),
    J12M = Table.NestedJoin(EAno, {"Unidade da Federação"}, DozeMeses, {"Unidade da Federação"}, "DozeMeses", JoinKind.LeftOuter),
    E12M = Table.ExpandTableColumn(J12M, "DozeMeses", {"variacao_ultimos_12_meses_pct"}, {"variacao_ultimos_12_meses_pct"}),

    MapaUF = #table(
        type table [unidade_federativa = text, uf = text],
        {
            {"Rondônia", "RO"}, {"Acre", "AC"}, {"Amazonas", "AM"}, {"Roraima", "RR"},
            {"Pará", "PA"}, {"Amapá", "AP"}, {"Tocantins", "TO"}, {"Maranhão", "MA"},
            {"Piauí", "PI"}, {"Ceará", "CE"}, {"Rio Grande do Norte", "RN"}, {"Paraíba", "PB"},
            {"Pernambuco", "PE"}, {"Alagoas", "AL"}, {"Sergipe", "SE"}, {"Bahia", "BA"},
            {"Minas Gerais", "MG"}, {"Espírito Santo", "ES"}, {"Rio de Janeiro", "RJ"},
            {"São Paulo", "SP"}, {"Paraná", "PR"}, {"Santa Catarina", "SC"},
            {"Rio Grande do Sul", "RS"}, {"Mato Grosso do Sul", "MS"}, {"Mato Grosso", "MT"},
            {"Goiás", "GO"}, {"Distrito Federal", "DF"}
        }
    ),
    Renomeado = Table.RenameColumns(E12M, {{"Unidade da Federação", "unidade_federativa"}}),
    ComUF = Table.NestedJoin(Renomeado, {"unidade_federativa"}, MapaUF, {"unidade_federativa"}, "MapaUF", JoinKind.LeftOuter),
    ExpandidoUF = Table.ExpandTableColumn(ComUF, "MapaUF", {"uf"}, {"uf"}),
    DataRef = Table.AddColumn(ExpandidoUF, "data_referencia", each #date(2026, 10, 1), type date),

    Brasil = Table.SelectRows(Brasil_PMC, each [periodo_codigo] = Periodo){0},
    DifM1 = Table.AddColumn(DataRef, "diferenca_mensal_vs_brasil_pp", each [variacao_mensal_ajustada_pct] - Brasil[variacao_mensal_ajustada_pct], type number),
    DifM12 = Table.AddColumn(DifM1, "diferenca_interanual_vs_brasil_pp", each [variacao_interanual_pct] - Brasil[variacao_interanual_pct], type number),
    Ordenado = Table.Sort(DifM12, {{"variacao_mensal_ajustada_pct", Order.Descending}, {"uf", Order.Ascending}}),
    Ranking = Table.AddIndexColumn(Ordenado, "ranking_mensal", 1, 1, Int64.Type),
    OrdenadoInteranual = Table.Sort(Ranking, {{"variacao_interanual_pct", Order.Descending}, {"uf", Order.Ascending}}),
    RankingInteranual = Table.AddIndexColumn(OrdenadoInteranual, "ranking_interanual", 1, 1, Int64.Type),
    Resultado = Table.ReorderColumns(RankingInteranual, {
        "ranking_mensal", "ranking_interanual", "uf", "unidade_federativa", "data_referencia",
        "variacao_mensal_ajustada_pct", "diferenca_mensal_vs_brasil_pp",
        "variacao_interanual_pct", "diferenca_interanual_vs_brasil_pp",
        "variacao_acumulada_ano_pct", "variacao_ultimos_12_meses_pct"
    })
in
    Resultado

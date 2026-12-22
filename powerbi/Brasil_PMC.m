let
    // PMC / tabela SIDRA 8880 / varejo restrito / volume de vendas.
    // Variáveis: 11708 (M/M-1 ajustada), 11709 (M/M-12),
    // 11710 (acumulado no ano) e 11711 (acumulado em 12 meses).
    PeriodoInicial = "202101",
    PeriodoFinal = "202610",

    ObterVariavel = (codigo as text, nomeColuna as text) as table =>
        let
            Url = "https://apisidra.ibge.gov.br/values/t/8880/n1/1/v/" & codigo & "/p/" & PeriodoInicial & "-" & PeriodoFinal & "/c11046/56734",
            Fonte = fnSIDRA(Url),
            Selecionado = Table.SelectColumns(Fonte, {"Mês (Código)", "Valor"}),
            Renomeado = Table.RenameColumns(Selecionado, {{"Mês (Código)", "periodo_codigo"}, {"Valor", nomeColuna}}),
            Numerico = Table.TransformColumns(Renomeado, {{nomeColuna, each Number.FromText(Text.Replace(Text.From(_), ",", "."), "en-US"), type number}})
        in
            Numerico,

    M1 = ObterVariavel("11708", "variacao_mensal_ajustada_pct"),
    M12 = ObterVariavel("11709", "variacao_interanual_pct"),
    Ano = ObterVariavel("11710", "variacao_acumulada_ano_pct"),
    DozeMeses = ObterVariavel("11711", "variacao_ultimos_12_meses_pct"),

    JuncaoM12 = Table.NestedJoin(M1, {"periodo_codigo"}, M12, {"periodo_codigo"}, "M12", JoinKind.LeftOuter),
    ExpandeM12 = Table.ExpandTableColumn(JuncaoM12, "M12", {"variacao_interanual_pct"}, {"variacao_interanual_pct"}),
    JuncaoAno = Table.NestedJoin(ExpandeM12, {"periodo_codigo"}, Ano, {"periodo_codigo"}, "Ano", JoinKind.LeftOuter),
    ExpandeAno = Table.ExpandTableColumn(JuncaoAno, "Ano", {"variacao_acumulada_ano_pct"}, {"variacao_acumulada_ano_pct"}),
    Juncao12M = Table.NestedJoin(ExpandeAno, {"periodo_codigo"}, DozeMeses, {"periodo_codigo"}, "DozeMeses", JoinKind.LeftOuter),
    Expande12M = Table.ExpandTableColumn(Juncao12M, "DozeMeses", {"variacao_ultimos_12_meses_pct"}, {"variacao_ultimos_12_meses_pct"}),

    DataReferencia = Table.AddColumn(Expande12M, "data_referencia", each #date(
        Number.FromText(Text.Start([periodo_codigo], 4)),
        Number.FromText(Text.End([periodo_codigo], 2)),
        1
    ), type date),
    AnoReferencia = Table.AddColumn(DataReferencia, "ano", each Date.Year([data_referencia]), Int64.Type),
    MesNumero = Table.AddColumn(AnoReferencia, "mes_numero", each Date.Month([data_referencia]), Int64.Type),
    MesNome = Table.AddColumn(MesNumero, "mes", each Date.ToText([data_referencia], "MMMM", "pt-BR"), type text),
    Tipos = Table.TransformColumnTypes(MesNome, {
        {"periodo_codigo", type text},
        {"variacao_mensal_ajustada_pct", type number},
        {"variacao_interanual_pct", type number},
        {"variacao_acumulada_ano_pct", type number},
        {"variacao_ultimos_12_meses_pct", type number}
    }),
    Ordenado = Table.Sort(Tipos, {{"data_referencia", Order.Ascending}}),
    Resultado = Table.ReorderColumns(Ordenado, {
        "data_referencia", "ano", "mes_numero", "mes", "periodo_codigo",
        "variacao_mensal_ajustada_pct", "variacao_interanual_pct",
        "variacao_acumulada_ano_pct", "variacao_ultimos_12_meses_pct"
    })
in
    Resultado

#!/usr/bin/env python3
"""Valida integridade, cobertura e principais totais das bases da PMC."""
from __future__ import annotations

import csv
import math
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "processed"
BRASIL = DATA / "pmc_brasil_mensal_2021_2026.csv"
UF = DATA / "pmc_ufs_outubro_2026.csv"
INDICADORES = DATA / "indicadores_brasil_outubro_2026.csv"
ANUAL = DATA / "resumo_anual.csv"
PDF_URL = "https://ftp.ibge.gov.br/Comercio_e_Servicos/Pesquisa_Mensal_de_Comercio/Fasciculo_Indicadores_IBGE/pmc_202610caderno.pdf"
SIDRA_URL = "https://sidra.ibge.gov.br/tabela/8880"
OFFICIAL_SOURCES = {PDF_URL, SIDRA_URL}


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8-sig", newline="") as file:
        return list(csv.DictReader(file))


def near(actual: float, expected: float, tolerance: float = 1e-9) -> bool:
    return math.isclose(actual, expected, rel_tol=0, abs_tol=tolerance)


def main() -> None:
    national = read_csv(BRASIL)
    ufs = read_csv(UF)
    indicators = read_csv(INDICADORES)
    annual = read_csv(ANUAL)

    assert len(national) == 70, f"Esperadas 70 observações nacionais; encontradas {len(national)}."
    dates = [date.fromisoformat(row["data_referencia"]) for row in national]
    assert len(set(dates)) == 70, "Há meses duplicados na série nacional."
    assert dates == sorted(dates), "Série nacional fora de ordem cronológica."
    assert dates[0] == date(2021, 1, 1) and dates[-1] == date(2026, 10, 1), "Período da série difere do snapshot documentado."

    for row in national:
        for field in ("variacao_mensal_ajustada_pct", "variacao_interanual_pct"):
            value = float(row[field])
            assert math.isfinite(value), f"Valor inválido em {field}: {row['data_referencia']}"
        assert row["url_fonte"].startswith("https://sidra.ibge.gov.br/"), "Link oficial SIDRA ausente."

    assert len(ufs) == 27, f"Esperadas 27 UFs; encontradas {len(ufs)}."
    siglas = [row["uf"] for row in ufs]
    assert len(set(siglas)) == 27, "Há UFs duplicadas."
    assert all(row["data_referencia"] == "2026-10-01" for row in ufs), "A base regional contém outro período."
    for row in ufs:
        mom = float(row["variacao_mensal_ajustada_pct"])
        yoy = float(row["variacao_interanual_pct"])
        assert near(mom - 0.1, float(row["diferenca_mensal_vs_brasil_pp"])), f"Diferença M/M inconsistente: {row['uf']}"
        assert near(yoy - 1.7, float(row["diferenca_interanual_vs_brasil_pp"])), f"Diferença interanual inconsistente: {row['uf']}"
        assert row["url_fonte"] in OFFICIAL_SOURCES, f"Fonte oficial do IBGE ausente para {row['uf']}"
        if row.get("url_extracao"):
            assert "apisidra.ibge.gov.br" in row["url_extracao"], f"URL de extração SIDRA ausente para {row['uf']}"

    mom_sorted = sorted(ufs, key=lambda row: (-float(row["variacao_mensal_ajustada_pct"]), row["uf"]))
    yoy_sorted = sorted(ufs, key=lambda row: (-float(row["variacao_interanual_pct"]), row["uf"]))
    assert [int(row["ranking_mensal"]) for row in mom_sorted] == list(range(1, 28)), "Ranking M/M inválido."
    assert [int(row["ranking_interanual"]) for row in yoy_sorted] == list(range(1, 28)), "Ranking interanual inválido."
    assert sum(float(row["variacao_mensal_ajustada_pct"]) > 0 for row in ufs) == 13
    assert sum(float(row["variacao_mensal_ajustada_pct"]) < 0 for row in ufs) == 14
    assert sum(float(row["variacao_interanual_pct"]) > 0 for row in ufs) == 17
    assert sum(float(row["variacao_interanual_pct"]) < 0 for row in ufs) == 10

    ce = next(row for row in ufs if row["uf"] == "CE")
    assert int(ce["ranking_mensal"]) == 13
    assert near(float(ce["variacao_mensal_ajustada_pct"]), 0.2)
    assert near(float(ce["variacao_interanual_pct"]), -0.7)

    expected_indicators = {
        "Variação M/M-1 com ajuste sazonal": 0.1,
        "Variação M/M-12": 1.7,
        "Variação acumulada no ano": 1.7,
        "Variação acumulada em 12 meses": 1.7,
    }
    observed = {row["indicador"]: float(row["valor_pct"]) for row in indicators}
    assert all(row["url_fonte"] in OFFICIAL_SOURCES for row in indicators), "Fonte oficial ausente nos indicadores do Brasil."
    assert observed == expected_indicators, "Indicadores nacionais não correspondem ao quadro oficial de outubro/2026."

    assert len(annual) == 6, "Resumo anual deve conter 2021–2026."
    assert annual[-1]["ano"] == "2026" and annual[-1]["meses_observados"] == "10"
    assert annual[-1]["tipo_periodo"] == "Período parcial"

    print("Validação concluída com sucesso.")
    print(f"Série nacional: {len(national)} meses ({dates[0]} a {dates[-1]}).")
    print("Abrangência estadual: 27 UFs | M/M: 13 altas e 14 quedas | Interanual: 17 altas e 10 quedas.")
    print(f"Ceará: {ce['variacao_mensal_ajustada_pct']}% M/M; {ce['variacao_interanual_pct']}% interanual; ranking M/M {ce['ranking_mensal']}º.")
    print("Brasil: +0,1% M/M; +1,7% M/M-12; +1,7% no ano; +1,7% em 12 meses.")


if __name__ == "__main__":
    main()

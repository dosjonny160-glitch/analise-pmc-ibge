#!/usr/bin/env python3
"""Recalcula o resumo descritivo anual a partir da série mensal nacional."""
from __future__ import annotations

import csv
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / "data" / "processed" / "pmc_brasil_mensal_2021_2026.csv"
OUTPUT = ROOT / "data" / "processed" / "resumo_anual.csv"


def main() -> None:
    with INPUT.open(encoding="utf-8-sig", newline="") as file:
        rows = list(csv.DictReader(file))
    if not rows:
        raise ValueError(f"A base nacional está vazia: {INPUT}")

    by_year: dict[int, list[dict[str, str]]] = defaultdict(list)
    for row in rows:
        by_year[int(row["ano"])].append(row)

    summary: list[dict[str, object]] = []
    latest_year = max(by_year)
    for year, year_rows in sorted(by_year.items()):
        mom = [float(row["variacao_mensal_ajustada_pct"]) for row in year_rows]
        yoy = [float(row["variacao_interanual_pct"]) for row in year_rows]
        best = max(year_rows, key=lambda row: float(row["variacao_mensal_ajustada_pct"]))
        worst = min(year_rows, key=lambda row: float(row["variacao_mensal_ajustada_pct"]))
        summary.append({
            "ano": year,
            "meses_observados": len(year_rows),
            "media_mensal_ajustada_pct": f"{sum(mom) / len(mom):.3f}",
            "media_interanual_pct": f"{sum(yoy) / len(yoy):.3f}",
            "meses_com_alta": sum(value > 0 for value in mom),
            "meses_com_queda": sum(value < 0 for value in mom),
            "meses_estaveis": sum(value == 0 for value in mom),
            "melhor_mes": f"{best['mes']}/{year}",
            "melhor_variacao_pct": f"{float(best['variacao_mensal_ajustada_pct']):.1f}",
            "pior_mes": f"{worst['mes']}/{year}",
            "pior_variacao_pct": f"{float(worst['variacao_mensal_ajustada_pct']):.1f}",
            "tipo_periodo": "Período parcial" if year == latest_year and len(year_rows) < 12 else "Ano completo",
        })

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    with OUTPUT.open("w", encoding="utf-8-sig", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=list(summary[0].keys()))
        writer.writeheader()
        writer.writerows(summary)

    print(f"Resumo anual atualizado: {OUTPUT}")
    print(f"Anos processados: {len(summary)}")


if __name__ == "__main__":
    main()

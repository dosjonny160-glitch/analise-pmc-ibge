#!/usr/bin/env python3
"""Gera a planilha de análise da PMC e uma prévia PNG/JPG a partir dos CSVs versionados."""
from __future__ import annotations

import csv
from datetime import date
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyBboxPatch
from openpyxl import Workbook
from openpyxl.chart import BarChart, LineChart, Reference
from openpyxl.chart.label import DataLabelList
from openpyxl.formatting.rule import ColorScaleRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.worksheet.table import Table, TableStyleInfo

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "processed"
OUTPUT = ROOT / "excel"
OUTPUT.mkdir(parents=True, exist_ok=True)

NAVY = "17324D"
BLUE = "2676A8"
TEAL = "2A9D8F"
GOLD = "E9B44C"
RED = "D66A5E"
INK = "233547"
MUTED = "64748B"
PALE = "F2F6FA"
WHITE = "FFFFFF"
BORDER = "D9E2EC"


def read_csv(name: str) -> list[dict[str, str]]:
    path = DATA / name
    with path.open(encoding="utf-8-sig", newline="") as file:
        return list(csv.DictReader(file))


def number(value: str) -> float:
    return float(str(value).replace(",", "."))


def pct(value: float) -> str:
    return f"{value:+.1f}%".replace(".", ",")


def load_inputs():
    national = read_csv("pmc_brasil_mensal_2021_2026.csv")
    ufs = read_csv("pmc_ufs_outubro_2026.csv")
    indicators = read_csv("indicadores_brasil_outubro_2026.csv")
    annual = read_csv("resumo_anual.csv")
    dictionary = read_csv("..") if False else read_csv("../metadata/dicionario_dados.csv")
    if len(national) != 70:
        raise ValueError(f"Série nacional deve conter 70 observações; foram encontradas {len(national)}.")
    if len(ufs) != 27 or len({row["uf"] for row in ufs}) != 27:
        raise ValueError("A base estadual deve conter 27 UFs distintas.")
    if len(indicators) != 4:
        raise ValueError("A tabela de indicadores nacionais deve conter quatro métricas.")
    return national, ufs, indicators, annual, dictionary


def style_sheet(ws, freeze: str = "A2"):
    ws.sheet_view.showGridLines = False
    ws.freeze_panes = freeze
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.page_setup.fitToWidth = 1
    ws.page_setup.fitToHeight = 0
    ws.sheet_view.zoomScale = 90


def add_table(ws, name: str, header_row: int = 1):
    end_col = ws.max_column
    end_row = ws.max_row
    if end_row <= header_row:
        return
    ref = f"A{header_row}:{ws.cell(end_row, end_col).coordinate}"
    table = Table(displayName=name, ref=ref)
    table.tableStyleInfo = TableStyleInfo(
        name="TableStyleMedium2",
        showFirstColumn=False,
        showLastColumn=False,
        showRowStripes=True,
        showColumnStripes=False,
    )
    ws.add_table(table)


def append_dataset(wb: Workbook, title: str, rows: list[dict[str, str]], sheet_name: str, table_name: str):
    ws = wb.create_sheet(sheet_name)
    style_sheet(ws)
    if not rows:
        ws.append(["Sem registros"])
        return ws
    headers = list(rows[0].keys())
    ws.append(headers)
    for row in rows:
        values = []
        for key in headers:
            value = row.get(key, "")
            if key in {
                "ano", "mes_numero", "meses_observados", "meses_com_alta",
                "meses_com_queda", "meses_estaveis", "ranking_mensal",
                "ranking_interanual",
            }:
                try:
                    value = int(value)
                except (TypeError, ValueError):
                    pass
            elif key.endswith("_pct") or key.endswith("_pp"):
                try:
                    value = number(value)
                except (TypeError, ValueError):
                    pass
            values.append(value)
        ws.append(values)

    for cell in ws[1]:
        cell.fill = PatternFill("solid", fgColor=NAVY)
        cell.font = Font(name="Aptos", color=WHITE, bold=True, size=10)
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
    ws.row_dimensions[1].height = 32
    for row in ws.iter_rows(min_row=2):
        for cell in row:
            cell.font = Font(name="Aptos", color=INK, size=10)
            cell.alignment = Alignment(vertical="center")
            if cell.column % 2 == 0:
                cell.fill = PatternFill("solid", fgColor="F7FAFC")
    for col_idx, header in enumerate(headers, start=1):
        max_len = max(len(str(header)), *(len(str(ws.cell(r, col_idx).value or "")) for r in range(2, min(ws.max_row, 100) + 1)))
        ws.column_dimensions[ws.cell(1, col_idx).column_letter].width = min(max(max_len + 3, 13), 34)
        if header.endswith("_pct"):
            for cells in ws.iter_cols(min_col=col_idx, max_col=col_idx, min_row=2):
                for cell in cells:
                    cell.number_format = '0.0"%"'
        elif header.endswith("_pp"):
            for cells in ws.iter_cols(min_col=col_idx, max_col=col_idx, min_row=2):
                for cell in cells:
                    cell.number_format = '0.0" p.p."'
        elif header == "data_referencia":
            for cells in ws.iter_cols(min_col=col_idx, max_col=col_idx, min_row=2):
                for cell in cells:
                    cell.number_format = "mmm/yy"
    add_table(ws, table_name)
    ws.auto_filter.ref = ws.dimensions
    return ws


def make_dashboard(wb: Workbook, national, ufs, indicators, annual):
    ws = wb.active
    ws.title = "Dashboard"
    ws.sheet_view.showGridLines = False
    ws.sheet_view.zoomScale = 85
    ws.freeze_panes = "A4"
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.page_setup.orientation = "landscape"
    ws.page_setup.paperSize = ws.PAPERSIZE_A3
    ws.page_setup.fitToWidth = 1
    ws.page_setup.fitToHeight = 1
    for col in range(1, 15):
        ws.column_dimensions[chr(64 + col)].width = 13

    ws.merge_cells("A1:N1")
    ws["A1"] = "DESEMPENHO DO COMÉRCIO VAREJISTA | BRASIL"
    ws["A1"].font = Font(name="Aptos Display", size=20, bold=True, color=WHITE)
    ws["A1"].fill = PatternFill("solid", fgColor=NAVY)
    ws["A1"].alignment = Alignment(vertical="center", horizontal="left")
    ws.row_dimensions[1].height = 38

    ws.merge_cells("A2:N2")
    ws["A2"] = "Pesquisa Mensal de Comércio (PMC) • IBGE/SIDRA • Varejo restrito • Referência: outubro/2026"
    ws["A2"].font = Font(name="Aptos", size=10, color=MUTED, italic=True)
    ws["A2"].alignment = Alignment(vertical="center")
    ws.row_dimensions[2].height = 24

    indicator_map = {row["indicador"]: number(row["valor_pct"]) for row in indicators}
    card_specs = [
        ("M/M-1 • AJUSTE SAZONAL", indicator_map["Variação M/M-1 com ajuste sazonal"], "vs. setembro/2026", BLUE),
        ("M/M-12 • INTERANUAL", indicator_map["Variação M/M-12"], "vs. outubro/2025", TEAL),
        ("ACUMULADO NO ANO", indicator_map["Variação acumulada no ano"], "janeiro a outubro/2026", GOLD),
        ("ACUMULADO EM 12 MESES", indicator_map["Variação acumulada em 12 meses"], "janela móvel de 12 meses", RED),
    ]
    starts = [1, 4, 7, 10]
    for (label, value, note, color), col in zip(card_specs, starts):
        c1 = ws.cell(4, col)
        c2 = ws.cell(4, col + 2)
        ws.merge_cells(start_row=4, start_column=col, end_row=4, end_column=col + 2)
        c1.value = label
        c1.fill = PatternFill("solid", fgColor=color)
        c1.font = Font(name="Aptos", size=9, color=WHITE, bold=True)
        c1.alignment = Alignment(horizontal="center", vertical="center")
        ws.merge_cells(start_row=5, start_column=col, end_row=6, end_column=col + 2)
        v = ws.cell(5, col)
        v.value = pct(value)
        v.fill = PatternFill("solid", fgColor=PALE)
        v.font = Font(name="Aptos Display", size=22, color=NAVY, bold=True)
        v.alignment = Alignment(horizontal="center", vertical="center")
        ws.merge_cells(start_row=7, start_column=col, end_row=7, end_column=col + 2)
        n = ws.cell(7, col)
        n.value = note
        n.fill = PatternFill("solid", fgColor=PALE)
        n.font = Font(name="Aptos", size=8, color=MUTED)
        n.alignment = Alignment(horizontal="center", vertical="center")

    ws.merge_cells("A9:N9")
    ws["A9"] = "LEITURA EXECUTIVA"
    ws["A9"].font = Font(name="Aptos", size=10, bold=True, color=WHITE)
    ws["A9"].fill = PatternFill("solid", fgColor=NAVY)
    ws["A9"].alignment = Alignment(vertical="center")
    ws.row_dimensions[9].height = 22

    ce = next(row for row in ufs if row["uf"] == "CE")
    narrative = (
        f"Brasil: {pct(indicator_map['Variação M/M-1 com ajuste sazonal'])} na margem e "
        f"{pct(indicator_map['Variação M/M-12'])} em relação a outubro/2025. "
        f"Ceará: {pct(number(ce['variacao_mensal_ajustada_pct']))} M/M-1 e "
        f"{pct(number(ce['variacao_interanual_pct']))} M/M-12. "
        "O recorte estadual refere-se somente a outubro/2026."
    )
    ws.merge_cells("A10:N11")
    ws["A10"] = narrative
    ws["A10"].font = Font(name="Aptos", size=10, color=INK)
    ws["A10"].alignment = Alignment(wrap_text=True, vertical="center")
    ws["A10"].fill = PatternFill("solid", fgColor="F2F6FA")
    ws.row_dimensions[10].height = 28
    ws.row_dimensions[11].height = 20

    # Source data sheets are created before charts are attached.
    monthly_sheet = wb["Brasil_Mensal"]
    line1 = LineChart()
    line1.title = "Variação mensal (M/M-1) — ajustada"
    line1.y_axis.title = "Variação (%)"
    line1.x_axis.title = "Mês"
    line1.style = 13
    line1.height = 7.4
    line1.width = 14
    line1.legend = None
    line1.y_axis.numFmt = '0.0"%"'
    line1.add_data(Reference(monthly_sheet, min_col=6, min_row=1, max_row=monthly_sheet.max_row), titles_from_data=True)
    line1.set_categories(Reference(monthly_sheet, min_col=5, min_row=2, max_row=monthly_sheet.max_row))
    line1.series[0].graphicalProperties.line.solidFill = BLUE
    line1.series[0].graphicalProperties.line.width = 26000
    line1.series[0].marker.symbol = "circle"
    line1.series[0].marker.size = 3
    ws.add_chart(line1, "A13")

    line2 = LineChart()
    line2.title = "Variação interanual (M/M-12)"
    line2.y_axis.title = "Variação (%)"
    line2.x_axis.title = "Mês"
    line2.style = 13
    line2.height = 7.4
    line2.width = 14
    line2.legend = None
    line2.y_axis.numFmt = '0.0"%"'
    line2.add_data(Reference(monthly_sheet, min_col=7, min_row=1, max_row=monthly_sheet.max_row), titles_from_data=True)
    line2.set_categories(Reference(monthly_sheet, min_col=5, min_row=2, max_row=monthly_sheet.max_row))
    line2.series[0].graphicalProperties.line.solidFill = TEAL
    line2.series[0].graphicalProperties.line.width = 26000
    line2.series[0].marker.symbol = "circle"
    line2.series[0].marker.size = 3
    ws.add_chart(line2, "H13")

    uf_sheet = wb["UFs_Outubro_2026"]
    bar = BarChart()
    bar.type = "bar"
    bar.style = 10
    bar.title = "Variação M/M-1 ajustada por UF — outubro/2026"
    bar.x_axis.title = "Variação (%)"
    bar.y_axis.title = "Unidade da Federação"
    bar.height = 10.0
    bar.width = 28
    bar.legend = None
    bar.x_axis.numFmt = '0.0"%"'
    bar.add_data(Reference(uf_sheet, min_col=6, min_row=1, max_row=uf_sheet.max_row), titles_from_data=True)
    bar.set_categories(Reference(uf_sheet, min_col=3, min_row=2, max_row=uf_sheet.max_row))
    bar.y_axis.scaling.orientation = "maxMin"
    bar.varyColors = False
    bar.series[0].graphicalProperties.solidFill = BLUE
    ws.add_chart(bar, "A29")

    ws.merge_cells("A51:N51")
    ws["A51"] = "Fonte: IBGE • Pesquisa Mensal de Comércio (PMC) • SIDRA, tabela 8880 | Volume de vendas — varejo restrito"
    ws["A51"].font = Font(name="Aptos", size=8, color=MUTED, italic=True)
    ws["A51"].alignment = Alignment(wrap_text=True)
    ws.merge_cells("A52:N52")
    ws["A52"] = "Nota: volume de vendas não equivale à receita nominal ou ao faturamento em reais. Indicadores com bases de comparação distintas não são intercambiáveis."
    ws["A52"].font = Font(name="Aptos", size=8, color=MUTED)
    ws["A52"].alignment = Alignment(wrap_text=True)
    ws.print_area = "A1:N52"


def create_workbook(national, ufs, indicators, annual, dictionary):
    wb = Workbook()
    wb.properties.title = "Análise do Comércio Varejista — PMC/IBGE"
    wb.properties.subject = "Volume de vendas do comércio varejista brasileiro"
    wb.properties.creator = "Jonny Santos"
    wb.properties.description = "Análise de dados públicos da Pesquisa Mensal de Comércio (IBGE/SIDRA)."

    append_dataset(wb, "Brasil mensal", national, "Brasil_Mensal", "tblBrasilMensal")
    append_dataset(wb, "UFs outubro 2026", ufs, "UFs_Outubro_2026", "tblUFsOut2026")
    append_dataset(wb, "Indicadores Brasil", indicators, "Indicadores_Brasil", "tblIndicadoresBrasil")
    append_dataset(wb, "Resumo anual", annual, "Resumo_Anual", "tblResumoAnual")
    append_dataset(wb, "Dicionário", dictionary, "Dicionario_Dados", "tblDicionario")
    make_dashboard(wb, national, ufs, indicators, annual)

    # Keep dashboard as the first and selected sheet.
    wb.active = 0
    wb.save(OUTPUT / "Analise_PMC_IBGE.xlsx")


def create_preview(national, ufs, indicators):
    plt.rcParams.update({
        "font.family": "DejaVu Sans",
        "font.size": 9,
        "axes.titlesize": 11,
        "axes.titleweight": "bold",
        "axes.labelcolor": "#536579",
        "xtick.color": "#536579",
        "ytick.color": "#536579",
        "text.color": "#233547",
    })
    navy, blue, teal, red, gold = "#17324D", "#2676A8", "#2A9D8F", "#D66A5E", "#E9B44C"
    bg, grid, ink, muted = "#F3F6FA", "#DCE5EE", "#233547", "#64748B"
    fig = plt.figure(figsize=(16, 10), facecolor=bg)
    gs = fig.add_gridspec(4, 2, left=0.055, right=0.965, top=0.82, bottom=0.08, hspace=0.68, wspace=0.22)

    fig.text(0.055, 0.955, "DESEMPENHO DO COMÉRCIO VAREJISTA | BRASIL", fontsize=19, weight="bold", color=navy)
    fig.text(0.055, 0.918, "Pesquisa Mensal de Comércio (PMC) • IBGE/SIDRA • Varejo restrito • Referência: outubro/2026", fontsize=10, color=muted)

    metric_map = {row["indicador"]: number(row["valor_pct"]) for row in indicators}
    cards = [
        ("M/M-1 • AJUSTADA", metric_map["Variação M/M-1 com ajuste sazonal"], "vs. setembro/2026", blue),
        ("M/M-12 • INTERANUAL", metric_map["Variação M/M-12"], "vs. outubro/2025", teal),
        ("ACUMULADO NO ANO", metric_map["Variação acumulada no ano"], "janeiro a outubro/2026", gold),
        ("ACUMULADO EM 12 MESES", metric_map["Variação acumulada em 12 meses"], "janela móvel de 12 meses", red),
    ]
    for i, (label, value, note, color) in enumerate(cards):
        x = 0.055 + i * 0.231
        ax = fig.add_axes([x, 0.835, 0.214, 0.065])
        ax.set_axis_off()
        rect = FancyBboxPatch((0, 0), 1, 1, boxstyle="round,pad=0.012,rounding_size=0.035",
                              transform=ax.transAxes, linewidth=0, facecolor="white")
        ax.add_patch(rect)
        ax.text(0.04, 0.76, label, color=color, fontsize=8, weight="bold", transform=ax.transAxes)
        ax.text(0.04, 0.36, pct(value), color=navy, fontsize=18, weight="bold", transform=ax.transAxes)
        ax.text(0.98, 0.13, note, color=muted, fontsize=7, ha="right", transform=ax.transAxes)

    dates = [date.fromisoformat(row["data_referencia"]) for row in national]
    mom = [number(row["variacao_mensal_ajustada_pct"]) for row in national]
    yoy = [number(row["variacao_interanual_pct"]) for row in national]
    xdates = [date(d.year, d.month, 1) for d in dates]

    ax1 = fig.add_subplot(gs[0:2, 0])
    ax1.plot(xdates, mom, color=blue, lw=2.0)
    ax1.axhline(0, color=muted, lw=0.9)
    ax1.fill_between(xdates, mom, 0, where=np.array(mom) >= 0, color=blue, alpha=0.10)
    ax1.fill_between(xdates, mom, 0, where=np.array(mom) < 0, color=red, alpha=0.10)
    ax1.set_title("Evolução mensal do volume de vendas (M/M-1 ajustada)", loc="left", pad=10, color=navy)
    ax1.set_ylabel("Variação (%)")
    ax1.xaxis.set_major_locator(mdates.YearLocator())
    ax1.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))
    ax1.grid(axis="y", color=grid, lw=0.7)
    ax1.spines[["top", "right", "left"]].set_visible(False)
    ax1.spines["bottom"].set_color(grid)

    ax2 = fig.add_subplot(gs[0:2, 1])
    ax2.plot(xdates, yoy, color=teal, lw=2.0)
    ax2.axhline(0, color=muted, lw=0.9)
    ax2.fill_between(xdates, yoy, 0, where=np.array(yoy) >= 0, color=teal, alpha=0.10)
    ax2.fill_between(xdates, yoy, 0, where=np.array(yoy) < 0, color=red, alpha=0.10)
    ax2.set_title("Evolução interanual do volume de vendas (M/M-12)", loc="left", pad=10, color=navy)
    ax2.set_ylabel("Variação (%)")
    ax2.xaxis.set_major_locator(mdates.YearLocator())
    ax2.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))
    ax2.grid(axis="y", color=grid, lw=0.7)
    ax2.spines[["top", "right", "left"]].set_visible(False)
    ax2.spines["bottom"].set_color(grid)

    ax3 = fig.add_subplot(gs[2:4, :])
    uf_sorted = sorted(ufs, key=lambda row: number(row["variacao_mensal_ajustada_pct"]))
    labels = [row["uf"] for row in uf_sorted]
    values = [number(row["variacao_mensal_ajustada_pct"]) for row in uf_sorted]
    colors = [red if v < 0 else teal for v in values]
    bars = ax3.barh(labels, values, color=colors, height=0.70)
    ax3.axvline(0, color=navy, lw=1.0)
    ax3.set_title("Variação mensal ajustada por Unidade da Federação — outubro/2026", loc="left", pad=10, color=navy)
    ax3.set_xlabel("Variação em relação ao mês anterior (%)")
    ax3.grid(axis="x", color=grid, lw=0.7)
    ax3.set_axisbelow(True)
    ax3.spines[["top", "right", "left"]].set_visible(False)
    ax3.spines["bottom"].set_color(grid)
    ax3.tick_params(axis="y", labelsize=7, length=0)
    ax3.tick_params(axis="x", labelsize=8)
    ce_index = labels.index("CE")
    bars[ce_index].set_edgecolor(navy)
    bars[ce_index].set_linewidth(1.2)

    fig.text(0.055, 0.035, "Fonte: IBGE • PMC/SIDRA, tabela 8880 | Volume de vendas — varejo restrito", fontsize=8, color=muted)
    fig.text(0.965, 0.035, "Projeto de análise de dados • Snapshot: out/2026", fontsize=8, color=muted, ha="right")
    fig.savefig(OUTPUT / "dashboard_preview.jpg", dpi=140, bbox_inches="tight", facecolor=bg, pil_kwargs={"quality": 88, "optimize": True})
    plt.close(fig)


def main():
    national, ufs, indicators, annual, dictionary = load_inputs()
    create_workbook(national, ufs, indicators, annual, dictionary)
    create_preview(national, ufs, indicators)
    print("Entregáveis gerados com sucesso:")
    print(f"- {OUTPUT / 'Analise_PMC_IBGE.xlsx'}")
    print(f"- {OUTPUT / 'dashboard_preview.jpg'}")
    print(f"- Série nacional: {len(national)} meses; UFs: {len(ufs)}")


if __name__ == "__main__":
    main()

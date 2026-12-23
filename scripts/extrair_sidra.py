#!/usr/bin/env python3
"""Extrai indicadores da PMC diretamente da API oficial do SIDRA.

Exemplo:
    python scripts/extrair_sidra.py --inicio 202101 --fim 202610

O script atualiza os CSVs em data/processed. A extração requer acesso à internet.
"""
from __future__ import annotations

import argparse
import csv
import json
import math
import time
import urllib.error
import urllib.request
import urllib.parse
from pathlib import Path
from typing import Any

TRANSIENT_HTTP_CODES = {403, 408, 425, 429, 500, 502, 503, 504}


def read_json_with_retry(
    request: urllib.request.Request,
    timeout: int = 90,
    attempts: int = 3,
) -> Any:
    """Lê uma resposta JSON com repetição limitada para falhas temporárias."""
    if attempts < 1:
        raise ValueError("attempts deve ser maior que zero.")

    for attempt in range(attempts):
        try:
            with urllib.request.urlopen(request, timeout=timeout) as response:
                return json.loads(response.read().decode("utf-8"))
        except urllib.error.HTTPError as exc:
            if exc.code not in TRANSIENT_HTTP_CODES or attempt == attempts - 1:
                raise
        except (urllib.error.URLError, TimeoutError, json.JSONDecodeError):
            if attempt == attempts - 1:
                raise

        # Espera curta e progressiva: 1s, 2s; não mantém o workflow preso.
        time.sleep(min(2 ** attempt, 8))

    raise RuntimeError("A leitura JSON terminou sem resposta e sem exceção.")

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "processed"
API_ROOT = "https://apisidra.ibge.gov.br/values"
API_V3_ROOT = "https://servicodados.ibge.gov.br/api/v3/agregados"
TABLE = "8880"
CLASSIFICATION = "c11046/56734"
SOURCE_TABLE = "https://sidra.ibge.gov.br/tabela/8880"
PDF_OCT2026 = "https://ftp.ibge.gov.br/Comercio_e_Servicos/Pesquisa_Mensal_de_Comercio/Fasciculo_Indicadores_IBGE/pmc_202610caderno.pdf"

METRICS = {
    "11708": "Variação M/M-1 com ajuste sazonal",
    "11709": "Variação M/M-12",
    "11710": "Variação acumulada no ano",
    "11711": "Variação acumulada em 12 meses",
}
MONTHS = [
    "Janeiro", "Fevereiro", "Março", "Abril", "Maio", "Junho",
    "Julho", "Agosto", "Setembro", "Outubro", "Novembro", "Dezembro",
]
UF_CODES = {
    "Rondônia": "RO", "Acre": "AC", "Amazonas": "AM", "Roraima": "RR",
    "Pará": "PA", "Amapá": "AP", "Tocantins": "TO", "Maranhão": "MA",
    "Piauí": "PI", "Ceará": "CE", "Rio Grande do Norte": "RN", "Paraíba": "PB",
    "Pernambuco": "PE", "Alagoas": "AL", "Sergipe": "SE", "Bahia": "BA",
    "Minas Gerais": "MG", "Espírito Santo": "ES", "Rio de Janeiro": "RJ",
    "São Paulo": "SP", "Paraná": "PR", "Santa Catarina": "SC",
    "Rio Grande do Sul": "RS", "Mato Grosso do Sul": "MS", "Mato Grosso": "MT",
    "Goiás": "GO", "Distrito Federal": "DF",
}


def build_url(level: str, variable: str, period: str) -> str:
    """Monta o endpoint da API SIDRA para nível, variável e período."""
    return f"{API_ROOT}/t/{TABLE}/{level}/v/{variable}/p/{period}/{CLASSIFICATION}"


def parse_sidra_payload(payload: list[dict[str, Any]]) -> list[dict[str, str]]:
    """Converte o formato de cabeçalho SIDRA em registros com nomes de campos."""
    if not payload:
        raise ValueError("Resposta vazia da API SIDRA.")
    headers = [str(value) for value in payload[0].values()]
    if "Valor" not in headers:
        raise ValueError("A resposta SIDRA não contém o campo 'Valor'.")
    records: list[dict[str, str]] = []
    for item in payload[1:]:
        values = list(item.values())
        if len(values) != len(headers):
            raise ValueError("Estrutura inesperada na resposta SIDRA.")
        records.append(dict(zip(headers, (str(value) for value in values))))
    return records


def parse_number(value: str) -> float:
    """Converte valores SIDRA em formato decimal brasileiro ou internacional."""
    text = str(value).strip().replace("%", "")
    if not text or text in {"-", "...", "X"}:
        raise ValueError(f"Valor ausente ou não numérico retornado pelo SIDRA: {value!r}")
    if "," in text:
        text = text.replace(".", "").replace(",", ".")
    number = float(text)
    if not math.isfinite(number):
        raise ValueError(f"Valor não finito retornado pelo SIDRA: {value!r}")
    return number


def parse_v3_payload(
    payload: list[dict[str, Any]],
    level: str,
) -> list[dict[str, str]]:
    """Converte o formato da API Agregados v3 para o esquema SIDRA usado no projeto."""
    if not isinstance(payload, list) or not payload:
        raise ValueError("A API Agregados v3 retornou uma resposta vazia ou inválida.")
    records: list[dict[str, str]] = []
    for variable_block in payload:
        for result in variable_block.get("resultados", []):
            for series in result.get("series", []):
                locality = series.get("localidade", {})
                locality_name = locality.get("nome", "")
                for point in series.get("serie", []):
                    for period_code, value in point.items():
                        row = {
                            "Mês (Código)": str(period_code),
                            "Valor": str(value),
                        }
                        if level == "n3/all":
                            row["Unidade da Federação"] = str(locality_name)
                        records.append(row)
    if not records:
        raise ValueError("A API Agregados v3 não retornou séries para a consulta solicitada.")
    return records


def fetch_variable_v3(
    level: str,
    variable: str,
    period: str,
) -> tuple[list[dict[str, str]], str]:
    """Consulta o endpoint oficial alternativo do IBGE para o mesmo agregado SIDRA."""
    locality = "N1[1]" if level == "n1/1" else "N3[all]"
    query = urllib.parse.urlencode({
        "localidades": locality,
        "classificacao": "11046[56734]",
    })
    url = (
        f"{API_V3_ROOT}/{TABLE}/periodos/{period}/"
        f"variaveis/{variable}?{query}"
    )
    request = urllib.request.Request(
        url,
        headers={
            "User-Agent": (
                "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
                "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
            ),
            "Accept": "application/json,text/plain,*/*",
            "Referer": "https://sidra.ibge.gov.br/",
        },
    )
    payload = read_json_with_retry(request, timeout=90, attempts=3)
    return parse_v3_payload(payload, level), url


def fetch_variable(level: str, variable: str, period: str) -> tuple[list[dict[str, str]], str]:
    """Consulta a API SIDRA clássica; em bloqueio, usa a API Agregados v3 do IBGE."""
    url = build_url(level, variable, period)
    request = urllib.request.Request(
        url,
        headers={
            "User-Agent": (
                "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
                "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
            ),
            "Accept": "application/json,text/plain,*/*",
            "Referer": "https://sidra.ibge.gov.br/",
        },
    )
    try:
        payload = read_json_with_retry(request, timeout=90, attempts=3)
        return parse_sidra_payload(payload), url
    except (urllib.error.URLError, TimeoutError, json.JSONDecodeError, ValueError) as direct_error:
        try:
            return fetch_variable_v3(level, variable, period)
        except (
            urllib.error.URLError,
            TimeoutError,
            json.JSONDecodeError,
            ValueError,
        ) as fallback_error:
            raise RuntimeError(
                f"Falha nas duas APIs oficiais do IBGE para a variável {variable}. "
                f"SIDRA clássico: {direct_error}; Agregados v3: {fallback_error}"
            ) from fallback_error


def month_from_code(code: str) -> tuple[str, int, int]:
    """Converte o período AAAAMM para data de referência e componentes."""
    value = str(code)
    if len(value) != 6 or not value.isdigit():
        raise ValueError(f"Código de período inválido: {code!r}")
    year, month = int(value[:4]), int(value[4:])
    if not 1 <= month <= 12:
        raise ValueError(f"Mês inválido no código SIDRA: {code!r}")
    return f"{year:04d}-{month:02d}-01", year, month


def write_csv(path: Path, rows: list[dict[str, Any]]) -> None:
    """Grava CSV em arquivo temporário e substitui o destino ao final."""
    if not rows:
        raise ValueError(f"Nenhum registro para gravar em {path}.")
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_suffix(path.suffix + ".tmp")
    with temp.open("w", encoding="utf-8-sig", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)
    temp.replace(path)


def index_by_month(records: list[dict[str, str]]) -> dict[str, float]:
    """Indexa os valores retornados pela API pelo código do mês."""
    result: dict[str, float] = {}
    for row in records:
        code = row.get("Mês (Código)")
        if code:
            if code in result:
                raise ValueError(
                    f"A API SIDRA retornou o período {code} mais de uma vez para a mesma consulta."
                )
            month_from_code(code)
            result[code] = parse_number(row["Valor"])
    if not result:
        raise ValueError("A resposta do SIDRA não retornou meses válidos.")
    return result


def main() -> None:
    parser = argparse.ArgumentParser(description="Atualiza as bases da PMC pela API oficial do SIDRA.")
    parser.add_argument("--inicio", default="202101", help="Primeiro período no formato AAAAMM (padrão: 202101).")
    parser.add_argument("--fim", default="202610", help="Último período no formato AAAAMM (snapshot atual: 202610).")
    args = parser.parse_args()
    start_date = month_from_code(args.inicio)[0]
    end_date = month_from_code(args.fim)[0]
    if start_date > end_date:
        parser.error("--inicio deve ser anterior ou igual a --fim.")
    if args.fim != "202610":
        parser.error("Este snapshot utiliza arquivos fixos de outubro/2026. Para outro mês, atualize também nomes de arquivos, validador, documentação e relatório.")
    period_range = f"{args.inicio}-{args.fim}"

    national_data: dict[str, dict[str, float]] = {}
    extraction_urls: list[str] = []
    for variable in ("11708", "11709"):
        records, url = fetch_variable("n1/1", variable, period_range)
        extraction_urls.append(url)
        for code, value in index_by_month(records).items():
            national_data.setdefault(code, {})[variable] = value

    national_rows: list[dict[str, Any]] = []
    for code in sorted(national_data):
        if set(national_data[code]) != {"11708", "11709"}:
            raise ValueError(f"Período {code} sem uma das duas variáveis históricas esperadas.")
        data_ref, year, month = month_from_code(code)
        national_rows.append({
            "data_referencia": data_ref,
            "ano": year,
            "mes_numero": month,
            "mes": MONTHS[month - 1],
            "mes_ano": f"{MONTHS[month - 1][:3].lower()}/{str(year)[-2:]}",
            "variacao_mensal_ajustada_pct": f"{national_data[code]['11708']:.1f}",
            "variacao_interanual_pct": f"{national_data[code]['11709']:.1f}",
            "fonte": "IBGE/SIDRA — API oficial, tabela 8880",
            "url_fonte": SOURCE_TABLE,
            "url_extracao": " | ".join(extraction_urls),
        })
    if len(national_rows) != len(national_data):
        raise AssertionError("Falha na consolidação da série nacional.")

    latest = args.fim
    national_latest: dict[str, float] = {}
    latest_urls: dict[str, str] = {}
    for variable in METRICS:
        records, url = fetch_variable("n1/1", variable, latest)
        values = index_by_month(records)
        if latest not in values:
            raise ValueError(f"O SIDRA não retornou {variable} para {latest}.")
        national_latest[variable] = values[latest]
        latest_urls[variable] = url

    uf_values: dict[str, dict[str, Any]] = {}
    uf_urls: list[str] = []
    for variable in METRICS:
        records, url = fetch_variable("n3/all", variable, latest)
        uf_urls.append(url)
        for row in records:
            name = row.get("Unidade da Federação")
            uf = UF_CODES.get(name or "")
            if not uf:
                continue
            uf_values.setdefault(
                uf,
                {"unidade_federativa": name, "data_referencia": month_from_code(latest)[0]},
            )[variable] = parse_number(row["Valor"])

    if len(uf_values) != 27:
        raise ValueError(f"A consulta regional retornou {len(uf_values)} UFs; eram esperadas 27.")
    required_uf_fields = {"unidade_federativa", "data_referencia", *METRICS.keys()}
    if any(not required_uf_fields.issubset(row.keys()) for row in uf_values.values()):
        raise ValueError("Uma ou mais UFs estão sem todos os indicadores requeridos.")

    brasil_mom = national_latest["11708"]
    brasil_yoy = national_latest["11709"]
    ordered_mom = sorted(uf_values, key=lambda uf: (-uf_values[uf]["11708"], uf))
    ordered_yoy = sorted(uf_values, key=lambda uf: (-uf_values[uf]["11709"], uf))
    rank_mom = {uf: index + 1 for index, uf in enumerate(ordered_mom)}
    rank_yoy = {uf: index + 1 for index, uf in enumerate(ordered_yoy)}

    source_url = PDF_OCT2026 if latest == "202610" else SOURCE_TABLE
    uf_rows: list[dict[str, Any]] = []
    for uf, row in uf_values.items():
        uf_rows.append({
            "ranking_mensal": rank_mom[uf],
            "ranking_interanual": rank_yoy[uf],
            "uf": uf,
            "unidade_federativa": row["unidade_federativa"],
            "data_referencia": row["data_referencia"],
            "variacao_mensal_ajustada_pct": f"{row['11708']:.1f}",
            "diferenca_mensal_vs_brasil_pp": f"{row['11708'] - brasil_mom:.1f}",
            "variacao_interanual_pct": f"{row['11709']:.1f}",
            "diferenca_interanual_vs_brasil_pp": f"{row['11709'] - brasil_yoy:.1f}",
            "variacao_acumulada_ano_pct": f"{row['11710']:.1f}",
            "variacao_ultimos_12_meses_pct": f"{row['11711']:.1f}",
            "url_fonte": source_url,
            "url_extracao": " | ".join(uf_urls),
        })
    uf_rows.sort(key=lambda row: int(row["ranking_mensal"]))

    descriptions = {
        "11708": ("Variação M/M-1 com ajuste sazonal", "mês anterior"),
        "11709": ("Variação M/M-12", "mesmo mês do ano anterior"),
        "11710": ("Variação acumulada no ano", "janeiro até o mês de referência"),
        "11711": ("Variação acumulada em 12 meses", "últimos 12 meses"),
    }
    indicator_rows = [{
        "data_referencia": month_from_code(latest)[0],
        "indicador": descriptions[code][0],
        "valor_pct": f"{national_latest[code]:.1f}",
        "base_comparacao": descriptions[code][1],
        "codigo_variavel_sidra": code,
        "url_fonte": source_url,
        "url_extracao": latest_urls[code],
    } for code in METRICS]

    write_csv(DATA / "pmc_brasil_mensal_2021_2026.csv", national_rows)
    write_csv(DATA / "pmc_ufs_outubro_2026.csv", uf_rows)
    write_csv(DATA / "indicadores_brasil_outubro_2026.csv", indicator_rows)
    print(f"Série nacional atualizada: {len(national_rows)} meses.")
    print("Base regional atualizada: 27 UFs e quatro indicadores.")
    print(f"Último período consultado: {latest}.")
    print("Execute scripts/recalcular_indicadores.py e scripts/validar_dados.py em seguida.")


if __name__ == "__main__":
    main()

import unittest
from unittest.mock import patch

import urllib.request
from urllib.error import HTTPError
from io import BytesIO

from scripts.extrair_sidra import (
    build_url,
    index_by_month,
    month_from_code,
    parse_number,
    parse_sidra_payload,
    read_json_with_retry,
)


class SidraParserTests(unittest.TestCase):
    def test_parse_sidra_header_and_record(self):
        payload = [
            {"D1C": "Mês (Código)", "D1N": "Mês", "V": "Valor"},
            {"D1C": "202610", "D1N": "outubro 2026", "V": "0,1"},
        ]
        result = parse_sidra_payload(payload)
        self.assertEqual(result[0]["Mês (Código)"], "202610")
        self.assertEqual(result[0]["Valor"], "0,1")

    def test_empty_payload_raises(self):
        with self.assertRaises(ValueError):
            parse_sidra_payload([])

    def test_parse_decimal_comma(self):
        self.assertEqual(parse_number("-9,6"), -9.6)

    def test_parse_thousands_separator(self):
        self.assertEqual(parse_number("1.234,5"), 1234.5)

    def test_parse_missing_value_raises(self):
        with self.assertRaises(ValueError):
            parse_number("-")

    def test_month_code(self):
        self.assertEqual(month_from_code("202610"), ("2026-10-01", 2026, 10))

    def test_invalid_month_code_raises(self):
        with self.assertRaises(ValueError):
            month_from_code("202613")



    def test_parse_non_finite_number_is_rejected(self):
        for value in ("NaN", "Infinity", "-Infinity"):
            with self.assertRaises(ValueError):
                parse_number(value)

    def test_duplicate_period_is_rejected(self):
        records = [
            {"Mês (Código)": "202610", "Valor": "0,1"},
            {"Mês (Código)": "202610", "Valor": "0,2"},
        ]
        with self.assertRaisesRegex(ValueError, "mais de uma vez"):
            index_by_month(records)

    def test_invalid_period_is_rejected_by_index(self):
        with self.assertRaisesRegex(ValueError, "Mês inválido"):
            index_by_month([{"Mês (Código)": "202613", "Valor": "0,1"}])



    def test_read_json_retries_transient_forbidden_response(self):
        request = urllib.request.Request("https://sidra.ibge.gov.br/teste")

        class FakeResponse:
            def __enter__(self):
                return self

            def __exit__(self, exc_type, exc, traceback):
                return False

            def read(self):
                return b'{"ok": true}'

        forbidden = HTTPError(
            request.full_url, 403, "Forbidden", hdrs=None, fp=BytesIO(b"blocked")
        )
        with patch(
            "urllib.request.urlopen",
            side_effect=[forbidden, FakeResponse()],
        ), patch("scripts.extrair_sidra.time.sleep") as sleep:
            result = read_json_with_retry(request, attempts=2)

        self.assertEqual(result, {"ok": True})
        sleep.assert_called_once_with(1)

    def test_read_json_does_not_retry_non_transient_http_errors(self):
        request = __import__("urllib.request").request.Request("https://sidra.ibge.gov.br/teste")
        not_found = HTTPError(
            request.full_url, 404, "Not Found", hdrs=None, fp=BytesIO(b"missing")
        )
        with patch("urllib.request.urlopen", side_effect=not_found) as urlopen:
            with self.assertRaises(HTTPError):
                read_json_with_retry(request, attempts=3)
        urlopen.assert_called_once()

    def test_build_official_api_url(self):
        url = build_url("n1/1", "11708", "202101-202610")
        self.assertIn("https://apisidra.ibge.gov.br/values", url)
        self.assertIn("/t/8880/n1/1/v/11708/p/202101-202610/c11046/56734", url)


if __name__ == "__main__":
    unittest.main()

import unittest

from scripts.extrair_sidra import (
    build_url,
    month_from_code,
    parse_number,
    parse_sidra_payload,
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

    def test_build_official_api_url(self):
        url = build_url("n1/1", "11708", "202101-202610")
        self.assertIn("https://apisidra.ibge.gov.br/values", url)
        self.assertIn("/t/8880/n1/1/v/11708/p/202101-202610/c11046/56734", url)


if __name__ == "__main__":
    unittest.main()

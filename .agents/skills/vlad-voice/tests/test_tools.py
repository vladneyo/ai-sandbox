"""Exercise calculations and explicit-contract checks through their public CLIs."""

import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SKILL = Path(__file__).resolve().parents[1]


def run_script(name, *args, input_text=None):
    return subprocess.run([sys.executable, str(SKILL / "scripts" / name), *args],
                          input=input_text, text=True, capture_output=True, timeout=5)


class CalculationTests(unittest.TestCase):
    def test_exact_decimal_and_precedence(self):
        for expression, expected in [("0.1 + 0.2", "0.3"), ("(40 * 12) * 3", "1440"),
                                     ("-2**2", "-4"), ("2**-3", "0.125")]:
            with self.subTest(expression=expression):
                result = run_script("calculate.py", "--", expression)
                self.assertEqual(result.returncode, 0, result.stderr)
                data = json.loads(result.stdout)
                self.assertEqual(data["result"], expected)
                self.assertFalse(data["inexact"])

    def test_rounding_and_metadata_are_explicit(self):
        result = run_script("calculate.py", "1 / 3", "--unit", "EUR/month",
                            "--assumption", "constant monthly price")
        data = json.loads(result.stdout)
        self.assertTrue(data["inexact"])
        self.assertEqual(data["precision"], 28)
        self.assertEqual(data["unit"], "EUR/month")
        self.assertEqual(data["assumptions"], ["constant monthly price"])
        self.assertIn("label_only", data["unit_semantics"])

    def test_invalid_or_dangerous_expressions_fail(self):
        expressions = ["1/0", "__import__('os').getcwd()", "open('x')", "x+1", "True+1",
                       "1j", "0x10", "[1][0]", "2**13", "4**0.5", "1e1001", "9e1000", "1e-1001",
                       "1e-1000 / 1e1000", "2//1", "1 +", "+".join(["1"] * 100)]
        for expression in expressions:
            with self.subTest(expression=expression):
                result = run_script("calculate.py", expression)
                self.assertEqual(result.returncode, 2)
                self.assertFalse(result.stdout)
                self.assertIn("error", json.loads(result.stderr))

    def test_length_and_metadata_bounds(self):
        for args in [("1" * 1001,), ("1", "--unit", ""), ("1", "--assumption", " ")]:
            self.assertEqual(run_script("calculate.py", *args).returncode, 2)


class ContractTests(unittest.TestCase):
    def call(self, text, contract=None):
        with tempfile.TemporaryDirectory() as temporary:
            args = ["--text", "-"]
            if contract is not None:
                path = Path(temporary) / "contract.json"
                path.write_text(contract if isinstance(contract, str) else json.dumps(contract),
                                encoding="utf-8")
                args.extend(["--contract", str(path)])
            return run_script("check_response.py", *args, input_text=text)

    def test_normalization_and_advisory_checks(self):
        result = self.call("IF the price stays fixed: 40   EUR/month; 480 EUR/year. In conclusion.", {
            "required_literals": ["40 EUR/month", "480 EUR/year"],
            "required_alternatives": [["if the price stays fixed", "assuming a fixed price"]],
            "avoid_phrases": ["in conclusion"], "manual_checks": ["Check the assumption's scope."]})
        self.assertEqual(result.returncode, 0, result.stderr)
        data = json.loads(result.stdout)
        self.assertEqual(data["literal_status"], "literal_requirements_satisfied")
        self.assertEqual(data["semantic_status"], "not_checked")
        self.assertEqual(len(data["warnings"]), 1)
        self.assertEqual(len(data["manual_checks_pending"]), 1)

    def test_missing_requirements_return_one(self):
        result = self.call("A short answer.", {
            "required_literals": ["480 EUR/year"], "required_alternatives": [["if", "unless"]]})
        self.assertEqual(result.returncode, 1)
        data = json.loads(result.stdout)
        self.assertEqual(data["missing_literals"], ["480 EUR/year"])
        self.assertEqual(data["missing_alternative_groups"], [["if", "unless"]])

    def test_negated_literal_does_not_claim_semantic_success(self):
        result = self.call("The value is NOT 480 EUR/year.", {"required_literals": ["480 EUR/year"]})
        self.assertEqual(result.returncode, 0)
        self.assertEqual(json.loads(result.stdout)["semantic_status"], "not_checked")

    def test_no_contract_and_repetition_remain_advisory(self):
        paragraph = "This is a repeated paragraph containing enough text to be a useful signal."
        result = self.call(paragraph + "\n\n" + paragraph)
        data = json.loads(result.stdout)
        self.assertEqual(result.returncode, 0)
        self.assertEqual(data["literal_status"], "no_literal_requirements")
        self.assertEqual(data["warnings"][0]["occurrences"], 2)

    def test_invalid_contracts_fail_closed(self):
        cases = [{"unknown": []}, {"required_literals": "value"}, {"required_literals": [True]},
                 {"required_alternatives": [[]]}, {"manual_checks": [""]}, [], "{broken",
                 '{"required_literals": [], "required_literals": []}',
                 {"avoid_phrases": ["a"] * 101}]
        for contract in cases:
            with self.subTest(contract=contract):
                result = self.call("An answer.", contract)
                self.assertEqual(result.returncode, 2)
                self.assertIn("error", json.loads(result.stderr))

    def test_blank_and_oversized_text_are_rejected(self):
        for text in [" \n", "a" * 1_000_001]:
            self.assertEqual(self.call(text).returncode, 2)


if __name__ == "__main__":
    unittest.main()

import os
from pathlib import Path
import subprocess
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
PROGRAMS = ("Pattern1", "Sumofdigits", "TemperatureConverter")
COMPILER = os.environ.get("CXX", "g++")


class ConsoleTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        directory = tempfile.TemporaryDirectory()
        cls.addClassCleanup(directory.cleanup)
        cls.binaries = {}
        for name in PROGRAMS:
            output = Path(directory.name) / f"{name}.exe"
            subprocess.run(
                [COMPILER, "-std=c++17", "-Wall", "-Wextra", "-Wpedantic", "-Werror",
                 str(ROOT / f"{name}.cpp"), "-o", str(output)],
                check=True, timeout=30,
            )
            cls.binaries[name] = output

    def run_program(self, program, user_input, expected_status=0):
        result = subprocess.run(
            [str(self.binaries[program])], input=user_input, text=True, encoding="utf-8",
            capture_output=True, timeout=3,
        )
        self.assertEqual(result.returncode, expected_status, (result.stdout, result.stderr))
        if expected_status == 0:
            self.assertEqual(result.stderr, "")
        return result

    def test_staircase_spacing(self):
        self.assertEqual(self.run_program("Pattern1", "3\n").stdout, "  #\n ##\n###\n")
        self.assertEqual(self.run_program("Pattern1", "0\n").stdout, "")
        rows = self.run_program("Pattern1", "100\n").stdout.splitlines()
        self.assertEqual(rows, [" " * (100 - row) + "#" * row for row in range(1, 101)])

    def test_staircase_invalid_input(self):
        for user_input in ("-1\n", "101\n", "4x\n", "2 5\n", ""):
            with self.subTest(user_input=user_input):
                result = self.run_program("Pattern1", user_input, 1)
                self.assertIn("integer from 0 to 100", result.stderr)

    def test_digit_sum(self):
        for number, expected in ((0, 0), (12345, 15), (-9870, 24), (2**63 - 1, 88), (-2**63, 89)):
            with self.subTest(number=number):
                self.assertIn(f"The sum of the digits is: {expected}\n",
                              self.run_program("Sumofdigits", f"{number}\n").stdout)

    def test_invalid_integer_input(self):
        for user_input in ("hello\n", "12.8\n", "42 7\n", "9223372036854775808\n", ""):
            with self.subTest(user_input=user_input):
                result = self.run_program("Sumofdigits", user_input, 1)
                self.assertIn("signed 64-bit integer", result.stderr)

    def test_temperature_round_trip_and_exit(self):
        result = self.run_program("TemperatureConverter", "1\n-12.5\n2\n98.6\n1\n37\n0\n")
        self.assertIn("-12.50 Celsius is 9.50 Fahrenheit.", result.stdout)
        self.assertIn("98.60 Fahrenheit is 37.00 Celsius.", result.stdout)
        self.assertIn("37.00 Celsius is 98.60 Fahrenheit.", result.stdout)
        self.run_program("TemperatureConverter", "")
        self.run_program("TemperatureConverter", "1\n0\n")

    def test_temperature_validation(self):
        for user_input, diagnostic in (
            ("7\n", "Choose 0, 1, or 2"),
            ("1z\n", "Choose 0, 1, or 2"),
            ("1\n", "Enter a finite temperature"),
            ("1\n12.5 F\n", "Enter a finite temperature"),
            ("2\nNaN\n", "Enter a finite temperature"),
            ("1\n1e308\n", "outside the numerical range"),
        ):
            with self.subTest(user_input=user_input):
                result = self.run_program("TemperatureConverter", user_input, 1)
                self.assertIn(diagnostic, result.stderr)


if __name__ == "__main__":
    unittest.main(verbosity=2)

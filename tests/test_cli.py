import subprocess
import sys
import unittest


def run_cli(*args):
    return subprocess.run(
        [sys.executable, "-m", "try_star", *args],
        capture_output=True,
        text=True,
        timeout=10,
    )


class CommandLineTests(unittest.TestCase):
    def test_default_height(self):
        result = run_cli()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(len(result.stdout.splitlines()), 5)

    def test_readme_example(self):
        result = run_cli("3")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout, "  *\n ***\n*****\n")
        self.assertEqual(result.stderr, "")

    def test_invalid_height(self):
        for value in ("0", "101", "abc", "2.5"):
            with self.subTest(value=value):
                result = run_cli(value)
                self.assertEqual(result.returncode, 2)
                self.assertEqual(result.stdout, "")
                self.assertIn("height", result.stderr)
                self.assertNotIn("Traceback", result.stderr)

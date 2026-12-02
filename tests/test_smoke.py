import contextlib
import importlib
import io
import unittest

import expected  # noqa: F401  (oracle imports nothing from the package)
from venue_handover import __version__, cli

MODULES = ["contracts", "store", "templates", "rounds", "evidence",
           "compare", "report", "server", "cli"]


class Smoke(unittest.TestCase):
    def test_modules_import(self):
        for m in MODULES:
            importlib.import_module(f"venue_handover.{m}")

    def test_help_and_version(self):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            self.assertEqual(cli.main([]), 0)
            with self.assertRaises(SystemExit) as e:
                cli.main(["--version"])
        self.assertEqual(e.exception.code, 0)
        self.assertIn(__version__, out.getvalue())

    def test_stub_exits_nonzero(self):
        err = io.StringIO()
        with contextlib.redirect_stderr(err):
            self.assertEqual(cli.main(["init"]), 1)
        self.assertIn("not implemented yet: see #2", err.getvalue())


if __name__ == "__main__":
    unittest.main()

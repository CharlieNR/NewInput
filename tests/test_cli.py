import contextlib
import io
import sys
import unittest
from unittest.mock import patch

from newinput import __version__
from newinput.__main__ import main


class CommandLineTests(unittest.TestCase):
    def test_version_flag_prints_installed_version(self):
        output = io.StringIO()
        with patch.object(sys, "argv", ["newimport", "--version"]):
            with contextlib.redirect_stdout(output):
                with self.assertRaises(SystemExit) as result:
                    main()

        self.assertEqual(result.exception.code, 0)
        self.assertEqual(output.getvalue().strip(), f"newimport {__version__}")


if __name__ == "__main__":
    unittest.main()

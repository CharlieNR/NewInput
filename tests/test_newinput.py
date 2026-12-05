import builtins
import unittest
from unittest.mock import patch

import newinput as ni


class NewInputTests(unittest.TestCase):
    def test_cap_uppercases_first_character_and_preserves_rest(self):
        with patch.object(builtins, "input", return_value="cHaRlIe"):
            self.assertEqual(ni.cap.input("Name: "), "CHaRlIe")

    def test_cap_handles_empty_input(self):
        with patch.object(builtins, "input", return_value=""):
            self.assertEqual(ni.cap.input("Name: "), "")

    def test_lower_converts_entire_response(self):
        with patch.object(builtins, "input", return_value="HELLO123"):
            self.assertEqual(ni.lower.input("Code: "), "hello123")

    def test_plain_input_does_not_transform(self):
        with patch.object(builtins, "input", return_value="cHaRlIe"):
            self.assertEqual(ni.input("Text: "), "cHaRlIe")


if __name__ == "__main__":
    unittest.main()

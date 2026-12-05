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

    def test_upper_converts_entire_response(self):
        with patch.object(builtins, "input", return_value="hello"):
            self.assertEqual(ni.upper.input("Word: "), "HELLO")

    def test_title_converts_to_title_case(self):
        with patch.object(builtins, "input", return_value="john smith"):
            self.assertEqual(ni.title.input("Name: "), "John Smith")

    def test_number_retries_then_returns_float(self):
        with patch.object(builtins, "input", side_effect=["not a number", "12.5"]):
            with patch("builtins.print"):
                self.assertEqual(ni.number.input("Number: "), 12.5)

    def test_number_rejects_non_finite_values(self):
        with patch.object(builtins, "input", side_effect=["nan", "inf", "4"]):
            with patch("builtins.print"):
                self.assertEqual(ni.number.input("Number: "), 4.0)

    def test_integer_retries_then_returns_int(self):
        with patch.object(builtins, "input", side_effect=["2.5", "12"]):
            with patch("builtins.print"):
                self.assertEqual(ni.integer.input("Age: "), 12)

    def test_email_retries_then_returns_trimmed_address(self):
        with patch.object(builtins, "input", side_effect=["not-an-email", "  test@example.com  "]):
            with patch("builtins.print"):
                self.assertEqual(ni.email.input("Email: "), "test@example.com")

    def test_yesno_accepts_all_supported_answers(self):
        cases = [("yes", True), ("YES", True), ("y", True), ("Y", True),
                 ("no", False), ("NO", False), ("n", False), ("N", False)]
        for answer, expected in cases:
            with self.subTest(answer=answer):
                with patch.object(builtins, "input", return_value=answer):
                    self.assertEqual(ni.yesno.input("Continue? "), expected)

    def test_yesno_retries_invalid_answer(self):
        with patch.object(builtins, "input", side_effect=["maybe", "y"]):
            with patch("builtins.print"):
                self.assertTrue(ni.yesno.input("Continue? "))

    def test_plain_input_does_not_transform(self):
        with patch.object(builtins, "input", return_value="cHaRlIe"):
            self.assertEqual(ni.input("Text: "), "cHaRlIe")


if __name__ == "__main__":
    unittest.main()

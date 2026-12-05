import builtins
import unittest
from unittest.mock import patch

import newinput as ni


class NewInputTests(unittest.TestCase):
    def test_cap_uppercases_first_character_and_preserves_rest(self):
        with patch.object(builtins, "input", return_value="cHaRlIe"):
            self.assertEqual(ni.cap("Name: "), "CHaRlIe")

    def test_cap_handles_empty_input(self):
        with patch.object(builtins, "input", return_value=""):
            self.assertEqual(ni.cap("Name: "), "")

    def test_lower_converts_entire_response(self):
        with patch.object(builtins, "input", return_value="HELLO123"):
            self.assertEqual(ni.lower("Code: "), "hello123")

    def test_upper_converts_entire_response(self):
        with patch.object(builtins, "input", return_value="hello"):
            self.assertEqual(ni.upper("Word: "), "HELLO")

    def test_title_converts_to_title_case(self):
        with patch.object(builtins, "input", return_value="john smith"):
            self.assertEqual(ni.title("Name: "), "John Smith")

    def test_number_retries_then_returns_float(self):
        with patch.object(builtins, "input", side_effect=["not a number", "12.5"]):
            with patch("builtins.print"):
                self.assertEqual(ni.number("Number: "), 12.5)

    def test_number_rejects_non_finite_values(self):
        with patch.object(builtins, "input", side_effect=["nan", "inf", "4"]):
            with patch("builtins.print"):
                self.assertEqual(ni.number("Number: "), 4.0)

    def test_integer_retries_then_returns_int(self):
        with patch.object(builtins, "input", side_effect=["2.5", "12"]):
            with patch("builtins.print"):
                self.assertEqual(ni.integer("Age: "), 12)

    def test_email_retries_then_returns_trimmed_address(self):
        with patch.object(builtins, "input", side_effect=["not-an-email", "  test@example.com  "]):
            with patch("builtins.print"):
                self.assertEqual(ni.email("Email: "), "test@example.com")

    def test_yesno_accepts_all_supported_answers(self):
        cases = [("yes", True), ("YES", True), ("y", True), ("Y", True),
                 ("no", False), ("NO", False), ("n", False), ("N", False)]
        for answer, expected in cases:
            with self.subTest(answer=answer):
                with patch.object(builtins, "input", return_value=answer):
                    self.assertEqual(ni.yesno("Continue? "), expected)

    def test_yesno_retries_invalid_answer(self):
        with patch.object(builtins, "input", side_effect=["maybe", "y"]):
            with patch("builtins.print"):
                self.assertTrue(ni.yesno("Continue? "))

    def test_password_uses_getpass(self):
        with patch("newinput.password.getpass.getpass", return_value="secret") as mocked:
            self.assertEqual(ni.password("Password: "), "secret")
            mocked.assert_called_once_with("Password: ")

    def test_blanks_is_password_alias(self):
        with patch("newinput.password.getpass.getpass", return_value="secret"):
            self.assertEqual(ni.blanks("Password: "), "secret")

    def test_star_echoes_mask_and_returns_original_text(self):
        from newinput import _star

        reader = iter(["s", "e", "c", "r", "e", "t", "\r"])
        with patch.object(_star, "_get_input_reader", return_value=(lambda: next(reader), lambda: None)):
            with patch.object(_star.sys.stdout, "write") as write:
                self.assertEqual(ni.star("Password: "), "secret")
        self.assertEqual(
            "".join(call.args[0] for call in write.call_args_list if call.args),
            "Password: ******\n",
        )

    def test_star_backspace_edits_value_and_mask(self):
        from newinput import _star

        reader = iter(["a", "b", "\b", "c", "\r"])
        with patch.object(_star, "_get_input_reader", return_value=(lambda: next(reader), lambda: None)):
            with patch.object(_star.sys.stdout, "write"):
                self.assertEqual(ni.star("Password: "), "ac")

    def test_choice_returns_selected_option(self):
        with patch.object(builtins, "input", side_effect=["purple", "Green"]):
            with patch("builtins.print"):
                self.assertEqual(ni.choice("Colour: ", ["Red", "Green"]), "Green")

    def test_choice_requires_nonempty_options(self):
        with self.assertRaises(ValueError):
            ni.choice("Colour: ", [])

    def test_range_is_inclusive_and_returns_float(self):
        with patch.object(builtins, "input", return_value="5"):
            self.assertEqual(ni.range("Rating: ", 1, 5), 5.0)

    def test_range_retries_out_of_bounds(self):
        with patch.object(builtins, "input", side_effect=["6", "3"]):
            with patch("builtins.print"):
                self.assertEqual(ni.range("Rating: ", 1, 5), 3.0)

    def test_range_rejects_reversed_bounds(self):
        with self.assertRaises(ValueError):
            ni.range("Rating: ", 5, 1)

    def test_phone_retries_invalid_number(self):
        with patch.object(builtins, "input", side_effect=["123", "+44 7700 900123"]):
            with patch("builtins.print"):
                self.assertEqual(ni.phone("Phone: "), "+44 7700 900123")

    def test_custom_validator_retries_then_returns_original(self):
        with patch.object(builtins, "input", side_effect=["ab", "valid123"]):
            with patch("builtins.print"):
                result = ni.custom("Code: ", lambda value: len(value) >= 5,
                                   error_message="Too short.")
        self.assertEqual(result, "valid123")

    def test_custom_error_message_is_used(self):
        with patch.object(builtins, "input", side_effect=["bad", "2"]):
            with patch("builtins.print") as mocked:
                self.assertEqual(ni.integer("Age: ", error_message="Try again."), 2)
        mocked.assert_called_once_with("Try again.")

    def test_plain_input_does_not_transform(self):
        with patch.object(builtins, "input", return_value="cHaRlIe"):
            self.assertEqual(ni.input("Text: "), "cHaRlIe")


if __name__ == "__main__":
    unittest.main()

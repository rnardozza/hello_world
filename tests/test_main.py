import string
import unittest

from main import build_charset, generate_password


class TestPasswordGenerator(unittest.TestCase):
    def test_build_charset_with_defaults(self):
        charset = build_charset(True, True, True, False)
        self.assertIn("A", charset)
        self.assertIn("a", charset)
        self.assertIn("0", charset)

    def test_build_charset_without_any_option_raises(self):
        with self.assertRaises(ValueError):
            build_charset(False, False, False, False)

    def test_generate_password_has_expected_length(self):
        charset = string.ascii_letters + string.digits
        password = generate_password(20, charset)
        self.assertEqual(len(password), 20)

    def test_generate_password_length_too_short_raises(self):
        with self.assertRaises(ValueError):
            generate_password(3, string.ascii_letters)


if __name__ == "__main__":
    unittest.main()

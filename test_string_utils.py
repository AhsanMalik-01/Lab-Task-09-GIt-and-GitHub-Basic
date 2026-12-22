import unittest

import string_utils


class TestStringUtilsRegression(unittest.TestCase):
    # Original regression tests
    def test_upper(self):
        self.assertEqual(string_utils.to_upper("hello"), "HELLO")

    def test_lower(self):
        self.assertEqual(string_utils.to_lower("HELLO"), "hello")

    def test_length(self):
        self.assertEqual(string_utils.get_length("hello"), 5)

    def test_reverse(self):
        self.assertEqual(string_utils.reverse_string("abc"), "cba")

    # Tests for the two added features
    def test_count_vowels(self):
        self.assertEqual(string_utils.count_vowels("Education"), 5)

    def test_is_palindrome(self):
        self.assertTrue(string_utils.is_palindrome("A man, a plan, a canal: Panama"))
        self.assertFalse(string_utils.is_palindrome("Python"))


if __name__ == "__main__":
    unittest.main()

import unittest
import string_utils


class TestStringUtilsRegression(unittest.TestCase):
    def test_upper(self):
        self.assertEqual(string_utils.to_upper("hello"), "HELLO")

    def test_lower(self):
        self.assertEqual(string_utils.to_lower("HELLO"), "hello")

    def test_length(self):
        self.assertEqual(string_utils.get_length("hello"), 5)

    def test_reverse(self):
        self.assertEqual(string_utils.reverse_string("abc"), "cba")


if __name__ == "__main__":
    unittest.main()

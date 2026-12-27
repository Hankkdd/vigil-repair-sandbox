import unittest

from orders import parse_amount


class ParseAmount(unittest.TestCase):
    def test_plain(self):
        self.assertEqual(parse_amount("NT$350"), 350)

    def test_grouped_amount(self):
        self.assertEqual(parse_amount("NT$7,246,519"), 7246519)

    def test_invalid_grouping(self):
        with self.assertRaises(ValueError):
            parse_amount("72,46")


if __name__ == "__main__":
    unittest.main()

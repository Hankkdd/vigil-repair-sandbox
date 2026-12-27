import unittest

from orders import parse_amount


class ParseAmount(unittest.TestCase):
    def test_plain(self):
        self.assertEqual(parse_amount("NT$350"), 350)


if __name__ == "__main__":
    unittest.main()

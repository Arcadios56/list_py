import unittest

def get_even_numbers(start, end):
    return list(range(start, end + 1, 2))

class TestGetEvenNumbers(unittest.TestCase):
    def test_get_even_numbers(self):
        self.assertEqual(get_even_numbers(2, 20), [2, 4, 6, 8, 10, 12, 14, 16, 18, 20])
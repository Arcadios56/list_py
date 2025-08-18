import unittest

def sum_numbers(n):
    return sum(range(1, n + 1))

class TestSumNumbers(unittest.TestCase):
    def test_sum_numbers(self):
        self.assertEqual(sum_numbers(50), 1275)

    def test_sum_numbers_small_n(self):
        self.assertEqual(sum_numbers(5), 15)

    def test_sum_numbers_n_1(self):
        self.assertEqual(sum_numbers(1), 1)


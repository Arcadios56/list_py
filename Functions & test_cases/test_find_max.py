import unittest

def find_max(numbers):
    return max(numbers)

class TestFindMax(unittest.TestCase):
    def test_find_max(self):
        numbers = [3, 5, 9, 2, 8]
        self.assertEqual(find_max(numbers), 9)

    def test_find_max_empty_list(self):
        with self.assertRaises(ValueError):
            find_max([])

    def test_find_max_single_element(self):
        numbers = [5]
        self.assertEqual(find_max(numbers), 5)


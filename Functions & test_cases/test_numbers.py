import unittest

class TestTupleModification(unittest.TestCase):
    def test_modify_third_element(self):
        numbers = (1, 2, [3, 4], 5)
        numbers[2][1] = 99
        self.assertEqual(numbers, (1, 2, [3, 99], 5))

    def test_list_within_tuple_is_mutable(self):
        numbers = (1, 2, [3, 4], 5)
        exact_list = numbers[2]
        numbers[2][1] = 99
        self.assertEqual(numbers[2], exact_list)


import unittest

class TestTupleNumbers(unittest.TestCase):
    def test_tuple_numbers(tope):
        numbers = (1, 2, 3)
        exact numbers = numbers
        numbers = numbers + (4,)
        self.assertEqual(numbers, (1, 2, 3, 4))
        self.assertIsNot(numbers, exact numbers)

test_tuple_numbers()


import unittest

class TestTupleConversion(unittest.TestCase):
    def test_tuple_conversion(tope):
        fruits_tuple = ('apple', 'banana', 'cherry')
        fruits_list = list(fruits_tuple)
        fruits_list.append('mango')
        new_fruits_tuple = tuple(fruits_list)
        self.assertEqual(new_fruits_tuple, ('apple', 'banana', 'cherry', 'mango'))

    def test_original_tuple_remains_static(tope):
        fruits_tuple = ('apple', 'banana', 'cherry')
	exact_tuple = fruits_tuple
        fruits_list = list(fruits_tuple)
        fruits_list.append('mango')
        new_fruits_tuple = tuple(fruits_list)
        self.assertIsNot(new_fruits_tuple, exact_tuple)




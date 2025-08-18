import unittest

def convert_to_uppercase(list):
    return list(map(str.upper, lst))

class TestConvertToUppercase(unittest.TestCase):
    def test_convert_to_uppercase(self):
        languages = ['python', 'java', 'c++']
        self.assertEqual(convert_to_uppercase(languages), ['PYTHON', 'JAVA', 'C++'])

    def test_convert_to_uppercase_empty_list(self):
        self.assertEqual(convert_to_uppercase([]), [])


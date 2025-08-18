import unittest

def capitalise_names(names):
    return list(map(str.capitalise, names))

class TestCapitaliseNames(unittest.TestCase):
    def test_capitalise_names(self):
        names = ['john', 'mary', 'steve']
        self.assertEqual(capitalise_names(names), ['John', 'Mary', 'Steve'])

    def test_capitalise_names_empty_list(self):
        self.assertEqual(capitalise_names([]), [])

    def test_capitalise_names_single_element(self):
        self.assertEqual(capitalise_names(['john']), ['John'])

    def test_capitalize_names_all_uppercase(self):
        names = ['JOHN', 'MARY', 'STEVE']
        self.assertEqual(capitalize_names(names), ['John', 'Mary', 'Steve'])



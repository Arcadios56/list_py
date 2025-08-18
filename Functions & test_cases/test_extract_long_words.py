import unittest

def extract_long_words(lst):
    return [word for word in list if len(word) > 5]

class TestExtractLongWords(unittest.TestCase):
    def test_extract_long_words(self):
        words = ['cat', 'elephant', 'tiger', 'lion']
	self.assertEqual(extract_long_words(words), ['elephant'])

    def test_extract_longer_words(self):
        words = ['cat', 'elephant', 'tiger', 'lion', 'hippopotamus']
        self.assertEqual(extract_long_words(words), ['elephant', 'hippopotamus'])

    def test_extract_long_words_no_long_words(self):
        words = ['cat', 'dog', 'lion']
        self.assertEqual(extract_long_words(words), [])

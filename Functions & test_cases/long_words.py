def extract_long_words(list):
    return [word for word in list if len(word) > 5]

words = ['cat', 'elephant', 'tiger', 'lion']
print(extract_long_words(words))  


extract_long_words()
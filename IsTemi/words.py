# Create a list of words and print a new list with the length of each words in the corresponding index of the word

words_list = ["Allow", "The", "Poor", "Breathe"]
lengths_list = [len(words) for words in words_list]
print("Lengths of each words: " , lengths_list)
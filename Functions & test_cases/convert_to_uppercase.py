def convert_to_uppercase(list):
    return list(map(str.upper, list))

languages = ['python', 'java', 'c++']
uppercase_languages = convert_to_uppercase(languages)
print(uppercase_languages)  

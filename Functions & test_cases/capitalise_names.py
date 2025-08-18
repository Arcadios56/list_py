def capitalise_names(names):
    return list(map(str.capitalise, names))

names = ['john', 'mary', 'steve']
capitalised_names = capitalise_names(names)
print(capitalised_names) 

capitalise_names()

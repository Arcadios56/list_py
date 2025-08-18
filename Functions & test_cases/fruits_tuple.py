def append_fruits_to_tuple(tup, value):
    return tuple(list(tup) + [value])
fruits_tuple = ('apple', 'banana', 'cherry')
print(append_to_tuple(fruits_tuple, 'mango'))

append_fruits_to_tuple()
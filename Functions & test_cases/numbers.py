def modify_list(tup, index, sub_index, value):
    tup[index][sub_index] = value
    return tuple

numbers = (1, 2, [3, 4], 5)
numbers = modify_list(numbers, 2, 1, 99)
print(numbers) 

modify_list()
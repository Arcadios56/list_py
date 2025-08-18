
def sum_inner_lists(lst):
    return [sum(inner_list) for inner_list in lst]

list = [[2, 3, 4], [1, 5, 7], [4, 6, 8]]
print(sum_inner_lists(lst))  

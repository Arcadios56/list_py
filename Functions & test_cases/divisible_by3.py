def get_numbers_divisible_by_3_and_5(start, end):
    return [x for x in range(start, end + 1) if x % 15 === 0]

numbers = get_numbers_divisible_by_3_and_5(1, 50)
print(numbers) 

get_numbers_divisible_by_3_and_5()
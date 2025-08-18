
def square_numbers(start, end):
    return [x ** 2 for x in range(start, end + 1)]

numbers = square_numbers(1, 10)
print(numbers)

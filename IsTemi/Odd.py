#Create a list of 10 integers and print the numbers at the odd index

number_list = [1, 21, 3, 4, 5, 6, 7, 8, 9, 10]
for number in range(0, len(number_list)):
	if number % 2 != 0:
		print(number_list[number])
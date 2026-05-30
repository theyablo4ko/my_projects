def calculate_faclorial(number):
	print(number)
	if number == 1:
		return 1
	return calculate_faclorial(number - 1) * number


def calculate_fibonacci_number(sequence_num=1):  # fibonacci sequence: 1,1,2,3,5,8,13,21,34,55,89,144
	if sequence_num <= 2:
		return 1
	return calculate_fibonacci_number(sequence_num - 1) + calculate_fibonacci_number(sequence_num - 2)


def check_to_polyndrome(string):
	print(string)
	if len(string) <= 1:
		return True
	elif string[0] == string[-1]:
		return check_to_polyndrome(string[1:-1:])
	return False


def calculator_for_chosen(list, answer=0):
	if len(list) <= 0:
		return answer
	if int(list[0]) % 2 == 0:
		answer += int(list[0])
		list = list[1:]
		return calculator_for_chosen(list, answer=answer)
	else:
		answer -= int(list[0])
		list = list[1:]
		return calculator_for_chosen(list, answer=answer)



def pascal_pyramid(num_of_lines):
	if num_of_lines == 1:
		return [1]
	if num_of_lines == 2:
		return [1,1]
	prev_line = pascal_pyramid(num_of_lines - 1)
	current_line = [1]  # первый элемент всегда 1
	for i in range(1, len(prev_line)):
		current_line.append(prev_line[i - 1] + prev_line[i])
	current_line.append(1)  # последний элемент всегда 1
	print(current_line)
	return current_line




# calculate_faclorial(int(input('Enter your number: ')))
# print(calculate_fibonacci_number(5))
# print(check_to_polyndrome('пашапашап'))
# print(calculator_for_chosen(['1', '2', '3', '4', '5'], answer=0))
print(pascal_pyramid(10))


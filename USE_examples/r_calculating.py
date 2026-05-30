r = 0

list_of_num = []

for number in range(500001, 10000001):
	r = 0
	if 5 > len(list_of_num):
		for divider in range(1, number + 1):
			if number % divider == 0:
				r += divider
		if str(r)[-1] == '6':
			list_of_num.append([number, r])

	else:
		break

for list in list_of_num:
	print(list[0], '     ', list[1])

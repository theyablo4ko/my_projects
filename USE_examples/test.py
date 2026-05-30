# print(open('file_A_cycling_race.txt', 'r').readlines()[1:])

# list = [28, 14, 99, 11, 92, 44, 47, 72, 92, 23, 15, 32, 14, 16, 97, 17, 50, 17, 91, 61, 28, 24, 35, 95, 96, 76, 84, 36, 20, 35, 45, 70, 34, 84, 44, 8, 19, 27, 88, 18, 21, 35, 71, 35, 89, 43, 52, 26, 42, 75, 32, 29, 69, 35, 31, 82, 52, 49, 38, 12, 1, 90, 10, 32, 36, 79, 23, 94, 15, 88, 52, 12, 30, 52, 67, 5, 100, 27, 64, 86, 4, 35, 98, 66, 12, 54, 41, 58, 29, 33, 47, 31, 97, 74, 61, 36, 58, 58, 3, 22, 92, 72, 28, 85, 98, 98, 26, 35, 82, 35]


def calculate_sum(list_of_point):
	sum_of_points = 0
	for point in list_of_point:
		sum_of_points += point[0] * point[1]
	return sum_of_points


def recalculating(rs,ls,center):
	ls, rs, center = [[ls[2][0], ls[2][1] + 1], [[center[0], center[1] + 1]],  # left_side
					  [[rs[2][0], rs[2][1] + 1],  # right_side
					   [rs[1][0], rs[1][1] + 1]]]  # center

list = [4, 5, 6, 7, 1]
left_sum = 0
right_sum = 0
ls = []
rs = []
center_i = (len(list)) / 2
center = list[int((len(list)) / 2)]
sum_list = []

dict_of_price = []




if int(center_i) % 2 == 0:
	# print('first if                           ')
	for num in range(0, int(center_i)):
		# print(center_i)
		num_i1 = list[(num + 1) % len(list)]
		num_i2 = list[((num + 1) % len(list)) * -1]
		rs.append([num_i1, num])
		ls.append([num_i2, num])
		# print(ls, '                 ', rs)

if int(center_i) % 2 == 1:
	# print('second if', center_i - 1)
	for num in range(0, int(center_i - 1)):
		# print(center_i)
		num_i1 = list[(num + 1) % len(list)]
		num_i2 = list[((num + 1) % len(list)) * -1]
		rs.append([num_i1, num])
		ls.append([num_i2, num])
	rs.append([list[int(center_i) % len(list)], int(center_i)])
	# print(ls, '                 ', rs)



print(ls, '                 ', rs)


copy_of_ls = ls
copy_of_rs = rs




print(recalculating(rs,ls,center))
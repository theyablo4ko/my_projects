from random import *

num_list = [8,2,1,3,4]


def number_sort(num_list):
	edited = 1
	while edited != 0:
		edited = 0
		for num_i in range(len(num_list)-1):
			if num_list[num_i] > num_list[num_i+1]:
				num_list[num_i], num_list[num_i+1] = num_list[num_i+1], num_list[num_i]
				edited += 1

	return num_list


def selection_sort(num_list):
    a = num_list.copy()
    for i in range(len(a)):
        min_index = i
        for j in range(i + 1, len(a)):
            if a[j] < a[min_index]:
                min_index = j
        a[i], a[min_index] = a[min_index], a[i]
    return a



def insertion_sort(num_list):
    a = num_list.copy()
    for i in range(1, len(a)):
        current = a[i]
        j = i - 1
        # двигаем элементы вправо, пока не найдём место для current
        while j >= 0 and a[j] > current:
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = current
    return a

def quick_sort(arr):
    if len(arr) <= 1:
        return arr

    # выбираем опору
    pivot = arr[len(arr) // 2]

    # делим на три части
    less = []
    equal = []
    greater = []

    for x in arr:
        if x < pivot:
            less.append(x)
        elif x == pivot:
            equal.append(x)
        else:
            greater.append(x)

    # сортируем меньше и больше и собираем всё вместе
    return quick_sort(less) + equal + quick_sort(greater)




for cycle in range(15):
	num_list = []
	for num in range(100):
		num_list.append(randint(1, 1000))

	print(f'\nYour sorted list, sir: {number_sort(num_list) == sorted(num_list)}.')


#nt, try next variant

for cur_num in num_list:
		bigger_then = 0
		for i, num in enumerate(sorted_num_list):
			# print(i, num , '\n')
			# print(f'Current num: {cur_num}, num: {num}, sorted_list: {sorted_num_list}, index: {i}', '\n')
			if not cur_num in sorted_num_list:
				# print('first for:', i, cur_num, num, sorted_num_list)
				if cur_num < num:
					# print('before add:', i, cur_num, num, sorted_num_list, '\n')
					if i != 0:
						sorted_num_list.insert(i, cur_num)
					else:
						sorted_num_list.insert(0, cur_num)
					# print('after add:', i, cur_num, num, sorted_num_list, '\n')
					break

				else:
					bigger_then += 1
					# print('else answer:', cur_num, num, sorted_num_list, '\n')
			else:
				break

		if not cur_num in sorted_num_list:
			sorted_num_list.insert(bigger_then, cur_num)
			# print('\n', cur_num, num, sorted_num_list)

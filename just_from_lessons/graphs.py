list_of_cityes = ['p1', 'p2', 'p3', 'p4', 'p5', 'p6', 'p7'] #

list_of_cityes = {'p1':{'p2':45,'p4':10},
				  'p2':{'p1':45,'p4':40},
				  'p3':{'p5':15,'p6':60},
				  'p4':{'p1':10,'p2':40,'p6':20,'p7':35},
				  'p5':{'p3':15,'p6':55},
				  'p6':{'p2':55,'p3':60,'p4':20,'p5':55,'p7':45},
				  'p7':{'p4':35,'p6':45}}

def find_all_near_cityes(city1):
	cityes = []
	for city in list_of_cityes:
		if city in city1:
			cityes.append(city)
	print(f'find_all_near_cityes return: {cityes}')
	return cityes

def calculate_way(from_, to):
	if
		ways = []
		way = []
		distance = 0
		cityes_near_from = find_all_near_cityes(from_)
		cityes_near_to = find_all_near_cityes(to)
		if f'{from_}' in cityes_near_to:
			print('city is connected by 1 way: ',from_[f'{to}'], cityes_near_to, from_)
			return from_[f'{to}']
		for nearest_city in cityes_near_from:
			if nearest_city in to:
				way.append(nearest_city)
				print('find new peace of way: ',nearest_city, way)
				way.append(to)

	return calculate_way()


print(calculate_way('p3', 'p7'))

def distance_between_stars(x1, y1, x2, y2):
	distance_between = (((x2 - x1) ** 2) + ((y2 - y1) ** 2)) ** 0.5
	return distance_between


def coordinate_from_file_to_list(file):
	opening_file = open(str(file)).readlines()
	coordinate_list = []

	for i in opening_file:
		coordinate_list.append(list(map(float, i.replace(",", ".").split())))

	return coordinate_list


def cluster_splitting(coord_list, barrier):
	cluster_1 = []
	cluster_2 = []
	cluster_3 = []
	for coords in coord_list:
		x = coords[0]
		y = coords[1]
		# if y > barrier:
		#     cluster_1.append(coords)
		# else:
		#     cluster_2.append(coords)
		if x < 10 and -6 < y < 20:
			cluster_1.append(coords)
		if 10 < x < 22 and -6 < y < 20:
			cluster_2.append(coords)
		if 22 < x and -6 < y < 20:
			cluster_3.append(coords)

	return cluster_1, cluster_2, cluster_3
	# return print(f"cluster 1: {cluster_1},                                                                              cluster_2: {cluster_2}")


sum_of_distance_between = [[],
						   [],
						   []]
sum_of_distances = 0

clusters = cluster_splitting(coordinate_from_file_to_list('file_B.txt'), 2)

for cluster_i, cluster in enumerate(clusters):
	for star_i, star in enumerate(cluster):
		sum_of_distances = 0
		for sec_star in cluster:
			sum_of_distances += distance_between_stars(star[0], star[1], sec_star[0], sec_star[1])

		sum_of_distance_between[cluster_i - 1].append([sum_of_distances, star])

# abcissa_between_a = (min(sum_of_distance_between[0])[1][0] + min(sum_of_distance_between[1])[1][0]) / 2
# ordinate_between_a = (min(sum_of_distance_between[0])[1][1] + min(sum_of_distance_between[1])[1][1]) / 2

print(min(sum_of_distance_between[0])[1][0], min(sum_of_distance_between[0])[1][1],
	  min(sum_of_distance_between[1])[1][0], min(sum_of_distance_between[1])[1][1],
	  min(sum_of_distance_between[2])[1][0], min(sum_of_distance_between[2])[1][1])

abcissa_between_b = (min(sum_of_distance_between[0])[1][0] + min(sum_of_distance_between[1])[1][0] +
					 min(sum_of_distance_between[2])[1][0]) / 3
ordinate_between_b = (min(sum_of_distance_between[0])[1][1] + min(sum_of_distance_between[1])[1][1] +
					  min(sum_of_distance_between[2])[1][1]) / 3

print(
	f'File B. Abcissa arithmetic mean: {int(abcissa_between_b * 10000)}, Ordinate arithmetic mean: {int(ordinate_between_b * 10000)}')

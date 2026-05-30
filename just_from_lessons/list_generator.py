#a = [i for i in range(10)]

#a = [str(i**3)[-2:] for i in range(10)]

# def qwe(n):
#     return n**2
# a = [qwe(i) for i in range(10)]

# z = [34, 456, 1, 34]
# a = [str(i) for i in z]

# a = [i**2 for i in range(10) if i%2==0]

# a = [i**2 if i%2==0 else i**3 for i in range(10)]

# fibonacci_numbers = [num]


# a = [num for num in range(1000) if num%11 == 0]
# def round_to_hundred(number):
# 	if number%2==0:
# 		number = round(number, -2)
# 	return number
# a = [round_to_hundred(num) for num in range(1000) if num%11 == 0 ]

# def qwe(u):
#     return u**2
#
# z = [456, 234, 56, 2324, 782]
# a = map(qwe, z)

# z = [456, 234, 56, 2324, 782]
# a = map(lambda u:u**2, z)

z = [456, 234, 56, 2324, 782]
a = map(str, z)

print(list(a))


print(a)




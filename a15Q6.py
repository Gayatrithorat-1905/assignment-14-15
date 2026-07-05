from functools import reduce

numbers = [12, 45, 7, 89, 34, 56]

minimum = reduce(lambda x, y: x if x < y else y, numbers)

print(minimum)
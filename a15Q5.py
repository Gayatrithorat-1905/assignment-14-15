from functools import reduce

# Input list
numbers = [12, 45, 7, 89, 34, 56]

# Using lambda with reduce()
maximum = reduce(lambda x, y: x if x > y else y, numbers)

# Output
print(maximum)
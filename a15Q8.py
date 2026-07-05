# Input list
numbers = [10, 15, 18, 20, 30, 45, 50, 60, 75, 90]

# Using lambda with filter()
result = list(filter(lambda x: x % 3 == 0 and x % 5 == 0, numbers))

# Output
print(result)
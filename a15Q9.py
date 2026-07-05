from functools import reduce

product = lambda lst: reduce(lambda x, y: x * y, lst)

numbers = [2, 3, 4, 5]
print(product(numbers))  

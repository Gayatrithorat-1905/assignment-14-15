strings = ["apple", "banana", "grapes", "kiwi", "orange", "mango", "watermelon"]

result = list(filter(lambda x: len(x) > 5, strings))

print(result)
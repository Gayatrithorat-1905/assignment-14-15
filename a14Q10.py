Largest = lambda a, b, c: a if (a >= b and a >= c) else (b if b>=c else c)

num1 = int(input("enter first number:"))

num2  = int(input("enter the second number:"))
num3  = int(input("enter the Third number:"))


print("Largest=", Largest(num1,num2, num3))


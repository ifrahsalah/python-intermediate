# 5. program that calculates the factorial of a number
number = int(input("enter a number:"))
factorial = 1
for i in range(1, number + 1):
    factorial = factorial * i
    print("factrorial", factorial)

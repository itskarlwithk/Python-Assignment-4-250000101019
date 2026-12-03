import math

num = float(input("Enter a non-negative number: "))
if num >= 0:
    print("Square root:", math.sqrt(num))
else:
    print("Cannot calculate square root of a negative number.")
def find_greatest(a, b, c):
    if a >= b and a >= c:
        print("Greatest number:", a)
    elif b >= a and b >= c:
        print("Greatest number:", b)
    else:
        print("Greatest number:", c)

n1 = float(input("Enter first number: "))
n2 = float(input("Enter second number: "))
n3 = float(input("Enter third number: "))
find_greatest(n1, n2, n3)
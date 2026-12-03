def sum_and_product(a, b):
    return a + b, a * b

x = float(input("Enter first number: "))
y = float(input("Enter second number: "))
total, prod = sum_and_product(x, y)
print("Sum:", total)
print("Product:", prod)
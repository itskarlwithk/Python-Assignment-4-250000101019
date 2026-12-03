import calc_module

a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

print("Addition:", calc_module.add(a, b))
print("Subtraction:", calc_module.subtract(a, b))
print("Multiplication:", calc_module.multiply(a, b))
print("Division:", calc_module.divide(a, b))
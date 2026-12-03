def factorial(n):
    if n < 0:
        return None
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result

num = int(input("Enter a non-negative integer: "))
fact = factorial(num)
if fact is not None:
    print(f"Factorial of {num}:", fact)
else:
    print("Factorial is not defined for negative numbers.")
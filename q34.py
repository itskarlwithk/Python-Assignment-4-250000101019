def count_case(text):
    upper = 0
    lower = 0
    for ch in text:
        if ch.isupper():
            upper += 1
        elif ch.islower():
            lower += 1
    return upper, lower

s = input("Enter a string: ")
u_count, l_count = count_case(s)
print("Uppercase letters:", u_count)
print("Lowercase letters:", l_count)
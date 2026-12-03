counter = 10

def increment():
    global counter
    counter += 5

print("Before function call:", counter)
increment()
print("After function call:", counter)
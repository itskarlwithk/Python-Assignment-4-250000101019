def find_largest(items):
    largest = items[0]
    for item in items:
        if item > largest:
            largest = item
    return largest

numbers = [18, 45, 7, 92, 31]
print("List:", numbers)
print("Largest element:", find_largest(numbers))
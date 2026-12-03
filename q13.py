import math

def circle_area(radius):
    return math.pi * radius * radius

r = float(input("Enter radius of the circle: "))
print("Area of circle:", round(circle_area(r), 2))
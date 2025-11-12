import math

def area_rectangle(a, b):
    """Calculating the area of a rectangle.\n
    Requires length and width as parameters."""
    return a * b

def area_triangle(base, height):
    """Calculating the area of a triangle.\n
    Requires base and height as parameters."""
    return 0.5 * base * height

def area_circle(r):
    """Calculating the area of a circle.\n
    Requires radius as parameter."""
    return math.pi * r * r

print("1 - Rectangle  2 - Triangle  3 - Circle")
choice = input("Enter number: ").strip()

if choice == "1":
    a = float(input("a: "))
    b = float(input("b: "))
    s = area_rectangle(a, b)
elif choice == "2":
    base = float(input("Base: "))
    height = float(input("Height: "))
    s = area_triangle(base, height)
elif choice == "3":
    r = float(input("Radius: "))
    s = area_circle(r)
else:
    print("Wrong choice")
    raise SystemExit

print(f"Area = {s:.2f} m\u00B2")
import math

# input coefficients
a = float(input("Enter coefficient a: "))
b = float(input("Enter coefficient b: "))
c = float(input("Enter coefficient c: "))

# Claculate the discrimant
discriminant = b**2 - 4*a*c

# Check if the discriminant is posititve, negative, or zero 
if discriminant > 0:

    # Two real and disstinct roots
    root1 = (-b + math.sqrt(discriminant)) / (2*a)
    root2 = (-b - math.sqrt(discriminant)) / (2*a)

    print(f"Root1: {root1}")
    print(f"Root2: {root2}")

elif discriminant == 0:

    # One real root (repeated)
    root = -b / (2*a)
    print(f"Root:  {root} ")
else:
    # Complex roots
    real_part = -b / (2*a)
    imaginary_part = math.sqrt(abs(discriminant)) / (2*a)
    print(f"Root1: {real_part} + {imaginary_part}i")
    print(f"Root2: {real_part} + {imaginary_part}i`")
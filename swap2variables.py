# Input two variables
a = input("Enter the value of the first variable (a): ")
b = input("Enter the value of the second variable (b): ")

# Display the original vlaues
print(f"Original vlaues: a = {a}, b = {b}")

# swap the vlaues using a temporary variable
temp = a
a = b
b = temp

# Display the swapped values
print(f"Swapped vlaues: a = {a}, b = {b}")
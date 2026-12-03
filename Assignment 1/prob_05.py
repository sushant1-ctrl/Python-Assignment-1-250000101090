# Question 5: Write a program to swap two variables

a = input("Enter first value: ")
b = input("Enter second value: ")

print(f"Before swap: a = {a}, b = {b}")

# Swap using temporary variable
temp = a
a = b
b = temp

print(f"After swap: a = {a}, b = {b}")

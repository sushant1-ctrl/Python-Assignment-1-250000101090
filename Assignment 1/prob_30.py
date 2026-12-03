# Question 30: Write a program to convert binary to decimal

binary = input("Enter a binary number: ")

try:
    decimal = int(binary, 2)
    print(f"Binary {binary} in decimal: {decimal}")
except ValueError:
    print("Invalid binary number")

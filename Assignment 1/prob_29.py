# Question 29: Write a program to convert decimal to binary

decimal = int(input("Enter a decimal number: "))
binary = bin(decimal)[2:]  # [2:] to remove '0b' prefix

print(f"Decimal {decimal} in binary: {binary}")

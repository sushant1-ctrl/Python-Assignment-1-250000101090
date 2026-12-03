# Question 25: Write a program to reverse a number

number = int(input("Enter a number: "))
sign = -1 if number < 0 else 1
reversed_number = sign * int(str(abs(number))[::-1])

print(f"Original number: {number}")
print(f"Reversed number: {reversed_number}")

# Question 24: Write a program to find the sum of digits

number = int(input("Enter a number: "))
sum_digits = sum(int(digit) for digit in str(abs(number)))

print(f"The sum of digits of {number} is: {sum_digits}")

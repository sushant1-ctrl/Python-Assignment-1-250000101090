# Question 21: Write a program to find the sum of natural numbers

n = int(input("Enter a positive integer: "))

if n < 0:
    print("Please enter a positive number")
else:
    sum_natural = n * (n + 1) // 2
    print(f"Sum of first {n} natural numbers: {sum_natural}")

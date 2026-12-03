# Question 17: Write a program to print the Fibonacci sequence

n = int(input("How many Fibonacci numbers to print? "))

a, b = 0, 1
count = 0

if n <= 0:
    print("Please enter a positive number")
elif n == 1:
    print(f"Fibonacci sequence: {a}")
else:
    print("Fibonacci sequence:")
    while count < n:
        print(a, end=" ")
        a, b = b, a + b
        count += 1
    print()  # New line

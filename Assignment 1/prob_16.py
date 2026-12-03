# Question 16: Write a program to display the multiplication table

num = int(input("Enter a number: "))
limit = int(input("Enter the limit: "))

print(f"\nMultiplication table of {num}:")
for i in range(1, limit + 1):
    print(f"{num} x {i} = {num * i}")

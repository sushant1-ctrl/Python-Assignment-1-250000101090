# Question 44: Write a program to multiply all items in a list

numbers = [1, 2, 3, 4, 5]

product = 1
for num in numbers:
    product *= num

print(f"List: {numbers}")
print(f"Product of all items: {product}")

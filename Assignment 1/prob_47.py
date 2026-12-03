# Question 47: Write a program to remove duplicates from a list

numbers = [1, 2, 3, 2, 4, 5, 3, 6, 1, 7, 8, 5]

unique_numbers = list(set(numbers))
print(f"Original list: {numbers}")
print(f"List without duplicates: {unique_numbers}")

# To preserve order
unique_ordered = []
for num in numbers:
    if num not in unique_ordered:
        unique_ordered.append(num)
print(f"List without duplicates (order preserved): {unique_ordered}")

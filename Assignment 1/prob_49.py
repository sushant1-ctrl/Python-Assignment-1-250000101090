# Question 49: Write a program to count the occurrence of an item in a list

numbers = [1, 2, 3, 2, 4, 2, 5, 6, 2, 7]

item = int(input("Enter a number to count: "))
count = numbers.count(item)

print(f"List: {numbers}")
print(f"The number {item} appears {count} times")

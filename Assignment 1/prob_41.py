# Question 41: Write a program to check if a key exists in a dictionary

my_dict = {'name': 'John', 'age': 25, 'city': 'New York'}

key = input("Enter a key to search: ")

if key in my_dict:
    print(f"Key '{key}' exists with value: {my_dict[key]}")
else:
    print(f"Key '{key}' does not exist in the dictionary")

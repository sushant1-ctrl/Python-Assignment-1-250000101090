# Question 42: Write a program to iterate over dictionaries

my_dict = {'name': 'Alice', 'age': 30, 'city': 'Paris', 'country': 'France'}

print("Iterating through dictionary:")
print("\nMethod 1 - Keys and Values:")
for key, value in my_dict.items():
    print(f"{key}: {value}")

print("\nMethod 2 - Only Keys:")
for key in my_dict.keys():
    print(key)

print("\nMethod 3 - Only Values:")
for value in my_dict.values():
    print(value)

# Question 37: Write a program to merge two dictionaries

dict1 = {'a': 1, 'b': 2, 'c': 3}
dict2 = {'c': 4, 'd': 5, 'e': 6}

print("Dictionary 1:", dict1)
print("Dictionary 2:", dict2)

merged = {**dict1, **dict2}
print("Merged dictionary:", merged)

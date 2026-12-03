# Question 50: Write a program to find common elements in two lists

list1 = [1, 2, 3, 4, 5, 6]
list2 = [4, 5, 6, 7, 8, 9]

common = list(set(list1) & set(list2))

print(f"List 1: {list1}")
print(f"List 2: {list2}")
print(f"Common elements: {common}")

# Question 48: Write a program to clone or copy a list

original = [1, 2, 3, 4, 5]

# Method 1: Using slice
copy1 = original[:]

# Method 2: Using list()
copy2 = list(original)

# Method 3: Using copy()
copy3 = original.copy()

print(f"Original list: {original}")
print(f"Copy 1 (slice): {copy1}")
print(f"Copy 2 (list): {copy2}")
print(f"Copy 3 (copy): {copy3}")

# Verify they are different objects
print(f"\nAre they the same object? {original is copy1}")

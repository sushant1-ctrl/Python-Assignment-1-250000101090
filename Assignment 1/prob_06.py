# Question 6: Write a program to generate a random number

import random

start = int(input("Enter start of range: "))
end = int(input("Enter end of range: "))

random_number = random.randint(start, end)
print(f"Random number between {start} and {end}: {random_number}")

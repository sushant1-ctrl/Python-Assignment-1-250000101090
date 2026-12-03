# Question 19: Write a program to remove punctuation from a string

import string

text = input("Enter a string: ")
no_punctuation = text.translate(str.maketrans('', '', string.punctuation))

print(f"Original: {text}")
print(f"Without punctuation: {no_punctuation}")

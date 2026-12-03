# Question 20: Write a program to sort words in alphabetical order

sentence = input("Enter a sentence: ")
words = sentence.split()
words.sort()

print("Words in alphabetical order:")
print(" ".join(words))

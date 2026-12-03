# Question 31: Write a program to find ASCII value of a character

char = input("Enter a character: ")

if len(char) == 1:
    ascii_value = ord(char)
    print(f"The ASCII value of '{char}' is: {ascii_value}")
else:
    print("Please enter only one character")

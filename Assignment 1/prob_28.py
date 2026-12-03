# Question 28: Write a program to count the number of digits

number = int(input("Enter a number: "))
count = len(str(abs(number)))

print(f"Number of digits in {number}: {count}")

# Question 32: Write a program to calculate simple interest

principal = float(input("Enter principal amount: "))
rate = float(input("Enter rate of interest: "))
time = float(input("Enter time period (years): "))

simple_interest = (principal * rate * time) / 100
print(f"Simple Interest: {simple_interest}")

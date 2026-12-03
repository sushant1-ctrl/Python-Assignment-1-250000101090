# Question 33: Write a program to calculate compound interest

principal = float(input("Enter principal amount: "))
rate = float(input("Enter rate of interest: "))
time = float(input("Enter time period (years): "))
n = int(input("Enter number of times interest is compounded per year: "))

amount = principal * (1 + rate/(100*n)) ** (n*time)
compound_interest = amount - principal

print(f"Compound Interest: {compound_interest:.2f}")
print(f"Total Amount: {amount:.2f}")

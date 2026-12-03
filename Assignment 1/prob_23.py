# Question 23: Write a program to find GCD of two numbers

def gcd(a, b):
    while b:
        a, b = b, a % b
    return a

num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

result = gcd(abs(num1), abs(num2))
print(f"The GCD of {num1} and {num2} is: {result}")

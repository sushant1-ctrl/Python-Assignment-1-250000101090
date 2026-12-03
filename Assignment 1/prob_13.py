# Question 13: Write a program to check if a number is prime

num = int(input("Enter a number: "))

if num <= 1:
    print(f"{num} is not a prime number")
elif num == 2:
    print(f"{num} is a prime number")
elif num % 2 == 0:
    print(f"{num} is not a prime number")
else:
    is_prime = True
    for i in range(3, int(num**0.5) + 1, 2):
        if num % i == 0:
            is_prime = False
            break
    
    if is_prime:
        print(f"{num} is a prime number")
    else:
        print(f"{num} is not a prime number")

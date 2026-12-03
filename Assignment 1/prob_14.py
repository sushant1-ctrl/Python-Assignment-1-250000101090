# Question 14: Write a program to print all prime numbers in an interval

start = int(input("Enter start of interval: "))
end = int(input("Enter end of interval: "))

print(f"Prime numbers between {start} and {end}:")

for num in range(start, end + 1):
    if num > 1:
        is_prime = True
        for i in range(2, int(num**0.5) + 1):
            if num % i == 0:
                is_prime = False
                break
        if is_prime:
            print(num, end=" ")

print()  # New line

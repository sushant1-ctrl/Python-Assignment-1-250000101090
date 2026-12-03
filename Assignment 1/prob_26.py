# Question 26: Write a program to find Armstrong number in an interval

start = int(input("Enter start of interval: "))
end = int(input("Enter end of interval: "))

print(f"Armstrong numbers between {start} and {end}:")

for num in range(start, end + 1):
    num_str = str(num)
    power = len(num_str)
    sum_of_powers = sum(int(digit) ** power for digit in num_str)
    
    if sum_of_powers == num:
        print(num, end=" ")

print()  # New line

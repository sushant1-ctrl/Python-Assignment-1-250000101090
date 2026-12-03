# Question 39: Write a program to get the current date and time

from datetime import datetime

now = datetime.now()

print("Current date and time:")
print(now.strftime("%Y-%m-%d %H:%M:%S"))
print(f"\nDate: {now.strftime('%B %d, %Y')}")
print(f"Time: {now.strftime('%I:%M:%S %p')}")

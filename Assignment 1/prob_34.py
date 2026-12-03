# Question 34: Write a program to print the calendar of a month

import calendar

year = int(input("Enter year: "))
month = int(input("Enter month (1-12): "))

print(f"\nCalendar for {month}/{year}:")
print(calendar.month(year, month))

print("Welcome to my Python program!")
hours = input("How many hours did you study today? ")
try:
hours = float(hours)
except ValueError:
print("Please enter a valid number")
exit()
weekly_hours = hours * 7
print("If you study this amount every day, you'll study", weekly_hours, "hours this week!")
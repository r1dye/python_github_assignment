print("Welcome to my Python program!") # welcome msg
hours = input("How many hours did you study today? ") # ask hours studies
try:
hours = float(hours) # try converting hours to float
except ValueError:
print("Please enter a valid number") # if it fails stop and show this message
exit()
weekly_hours = hours * 7 # weekly study hours
print("If you study this amount every day, you'll study", weekly_hours, "hours this week!")
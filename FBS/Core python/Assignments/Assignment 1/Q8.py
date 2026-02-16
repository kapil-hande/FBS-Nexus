# input total number of days
days = int(input("Enter number of days: "))

# calculate years
years = days // 365
remaining_days = days % 365

# calculate weeks
weeks = remaining_days // 7
days_left = remaining_days % 7

# display result
print("years =",years)
print("weeks =",weeks)
print("days =",days_left)
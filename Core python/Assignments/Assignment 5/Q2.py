# Input number of students
n = int(input("Enter number of students: "))

sum_percentage = 0

for i in range(1, n + 1):
    print("\nEnter marks for Student", i)
    
    total = 0
    for j in range(1, 6):
        marks = float(input("Enter marks of Subject " + str(j) + ": "))
        total += marks
    print("total subject of marks",total)
    percentage = total / 5
    print("Percentage of Student", i, "=", percentage)
    
    sum_percentage += percentage

average = sum_percentage / n
print("\nAverage Percentage of all students =", average)
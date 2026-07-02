marks = int(input("Enter the marks: "))

if marks > 90:
    print("grade A+")
elif marks <90 and marks > 80:
    print("grade A")
elif marks < 70 and marks > 50:
    print("garde B")
elif marks > 35 and marks < 40:
    print("grade c")
else:
    print("fail")
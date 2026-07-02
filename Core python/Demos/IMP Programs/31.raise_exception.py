num = int(input("Enter a positive number: "))
if num < 0:
    raise Exception("Number Must Be Positive.")

else:
    print("You Entered: ",num)
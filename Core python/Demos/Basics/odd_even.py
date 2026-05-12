#take input from a user
start=int(input("Enter a starting number : "))
end=int(input("Enter a ending number : "))
for i in range(start,end+1):
    if i%2==0: #1%2=1 , 2%2=0, 3%2=1, 4%2=2, 5%2=1
        print(f"{i} is a even number")
  
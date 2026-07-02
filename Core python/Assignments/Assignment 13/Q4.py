# Generate dictionary containing numbers (1 to n) in the form (x,x*x)

n =int(input("Enter n: "))
d={}

for i in range(1,n+1):
    d[i] = i*i
print(d)    
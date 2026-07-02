from threading import Thread

def square(num):
    for i in range(num+1):
        print(i, "square:", i * i)
      
def cube(num):
    for i in range(num+1):
        print(i, "cube:", i * i * i)
        
t1 = Thread(target=square, args=(10,))
t2 = Thread(target=cube, args=(10,))

t1.start()
t2.start()

t1.join()
t2.join()

print("Both threads finished.")
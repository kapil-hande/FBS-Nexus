from threading import Thread

def square():
    for i in range(1,10):
        print("Square: {i}: {square}".format(i=i, square=i * i))

def cube():
    for i in range(1,10):
        print("Cube: {i}: {cube}".format(i=i, cube=i * i * i))

if __name__ == "__main__":
    t1 = Thread(target=square, args=())
    t2 = Thread(target=cube, args=())

    t1.start()
    t2.start()

    t1.join()
    t2.join()

    print("Done!")


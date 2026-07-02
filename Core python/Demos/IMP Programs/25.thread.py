import threading

def demo(name):
    for ch in name:
        print(ch)

t1 = threading.Thread(target=demo, args=("kapil hande",))
print(type(t1))
t1.start()
t1.join()
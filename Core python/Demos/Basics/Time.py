import time 
start_time = time.time()

for i in range(0,10000):
    print()

end_time = time.time()

runtime = end_time - start_time
print(f"Runtime: {runtime:.6f} second")
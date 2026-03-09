import time

start_time = time.time()
a = [i for i in range(0, 200)]
b = [i for i in range(200, 400)]
c = []

for i in range(0, len(a)):
    c.append(a[i]+b[i])
print(c)
print(f'time take:{time.time()-start_time}')
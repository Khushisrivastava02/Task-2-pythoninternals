# Q2: Global Interpreter Lock (GIL) demonstration with multiprocessing
import multiprocessing

def cpu_task():
    sum([i*i for i in range(10**6)])

processes = [multiprocessing.Process(target=cpu_task) for _ in range(4)]
for p in processes: p.start()
for p in processes: p.join()
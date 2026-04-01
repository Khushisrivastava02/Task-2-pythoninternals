# Q21: Threading vs Multiprocessing vs Asyncio
import threading, multiprocessing, asyncio

def task():
    print("Task executed")

# Threading
t = threading.Thread(target=task)
t.start(); t.join()

# Multiprocessing
p = multiprocessing.Process(target=task)
p.start(); p.join()

# Asyncio
async def async_task():
    print("Async task executed")

asyncio.run(async_task())
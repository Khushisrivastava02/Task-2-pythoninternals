# Q23: Profiling
import cProfile

def work():
    sum([i*i for i in range(10**6)])

cProfile.run("work()")
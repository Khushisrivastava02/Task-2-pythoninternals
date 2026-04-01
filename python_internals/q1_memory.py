# Q1: Python Memory Management, Reference Counting, Circular References
import sys, gc

a = []
b = [a]
a.append(b)

print("Reference count of a:", sys.getrefcount(a))
gc.collect()  # handle circular references
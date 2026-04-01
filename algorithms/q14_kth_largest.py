# Q14: Kth largest element
import heapq

def kth_largest(arr, k):
    return heapq.nlargest(k, arr)[-1]

print(kth_largest([3,2,1,5,6,4], 2))  # 5
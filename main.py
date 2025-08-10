from minHeap import MinHeap
from maxHeap import MaxHeap
# Exercise 1 — Kth smallest element in an unsorted array
# Problem: Given an array A and an integer k (1-indexed), find the kth smallest element. Approaches:
# Min-heap: build min-heap O(n), pop k−1 times, answer at next pop O(k log n).

def kth_smallest_using_min_heap(arr, k): # O(n+ k*log(n))
  if k < 1 or k > len(arr):
    return print("k must be between 1 and len(arr)")
  heap = MinHeap(arr) # O(n) to build the heap
  print(heap)
  for _ in range(k-1): # pop k-1 times
    heap.pop() # O(log n)

  # then pop the k-th smallest
  return heap.pop()


if __name__ == "__main__":
  arr = [7, 10, 4, 3, 20, 15]
  
  print(kth_smallest_using_min_heap(arr, 3))
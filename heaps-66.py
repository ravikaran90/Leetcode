import heapify

class HeapOperations:
    def min_max_heap(n):
        heapq.heapify(n)
        print("Min Heap:",n)
        heapq._heapify_max(n)
        print("Max Heap:",n)

def main():
    n=[9,6,43,89,80,23,5,2,135]
    a=HeapOperations()
    a.min_max_heap(n)

if __name__=="__main__":
    main()

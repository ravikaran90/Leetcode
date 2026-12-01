import heapify

def heaps(n):
    heapq.heapify(n)
    print("Min Heap:",n)
    heapq._heapify_max(n)
    print("Max Heap:",n)

def main():
    heaps(n)

if __name__=="__main__":
    main()

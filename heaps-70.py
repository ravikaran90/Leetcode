import heapq

def heaps(n):
    heapq.heapify(n)
    print("Min Heap:",n)
    heapq._heapify_max(n)
    print("Max Heap:",n)

def main():
    n=[34,90,21,8,2,93,12,4,134,98]
    heaps(n)

if __name__=="__main__":
    main()

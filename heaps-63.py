import heapq

def heaps(nums):
  min_heap=heapq.heapify(nums)
  print("Min Heap:",min_heap)

def main():
  nums=[57,23,78,12,86,4,35,21,39,90,45,70]
  res=heaps(nums)
  print("Result:",res)

if __name__=="__main__":
  main()

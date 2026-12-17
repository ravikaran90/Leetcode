from collections import deque

class Node:
  def __init__(self,val,left=None,right=None):
    self.val=val
    self.left=left
    self.right=right

def bfs(root):
  res=[]
  

def main():
  root=Node(50)
  root.left=Node(55)
  root.right=Node(25)
  res=bfs(root)
  print("BFS:",res)

if __name__=="__main__":
    main()

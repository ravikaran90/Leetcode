from collections import deque

class Node:
  def __init__(self,val,left=None,right=None):
    self.val=val
    self.left=left
    self.right=right

def bfs():
  res=[]
  q=deque([root])
  while q:
    

def main():
  root=Node(78)
  root.left=Node(45)
  root.right=Node(40)
  root.left.left=Node(89)
  root.right.right=Node(32)
  res=bfs(root)
  print("Result:",res)

if __name__=="__main__":
  main()

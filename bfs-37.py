class Node:
  def __init__(self,val,left=None,right=None):
      self.val=val
      self.left=left
      self.right=right

class Solution:
  def bfs(self,n):
    res=[]

def main():
  root=Node(50)
  root.left=Node(10)
  res=bfs(root)
  print("Result:",res)

if __name__=="__main__":
  main()

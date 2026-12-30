from collections import deque

class Node:
  def __init__(self,val,left=None,right=None):
    self.val=val
    self.left=left
    self.right=right

class Solution:
  def bfs(self,root):
    res=[]

def main():
  root=Node(75)
  root.left=Node(55)
  root.right=Node(23)
  root.left.left=Node(58)
  res=bfs(root)

if __name__=="__main__":
  main()

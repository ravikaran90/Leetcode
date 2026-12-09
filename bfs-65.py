class Node:
  def __init__(self,val,left=None,right=None):
    self.left=left
    self.val=val
    self.right=right
    
def bfs(root):
  res=[]

def main():
  root=Node(25)
  res=bfs(root)
  print("BFS:",res)

if __name__=="__main__":
    main()

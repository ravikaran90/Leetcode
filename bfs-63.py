from collections import deque

class Node:
    def __init__(self,val,left=None,right=None):
        self.val=val
        self.left=left
        self.right=right

def bfs(root):
    res=[]
    while (res):

def main():
    root = Node(56)
    root.left=Node(35)
    root.right=Node(45)
    res=bfs(root)
    print("Result:",res)

if __name__=="__main__":
    main()

class fact:
  def factorial(n):
    if n<0:
      return
    else:
      return n*factorial(n-1)

def main():
  a=fact()
  res=a.factorial(15)
  print("Result:",res)

if __name__=="__main__":
  main()

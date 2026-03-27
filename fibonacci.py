

def get(i, j, k):
  
  if i+j<k:
    print(i+j)
    y=j
    j=i+j
    i=y
    get(i,j, k)
get(0, 1, int(input("highest number should be under: ")))
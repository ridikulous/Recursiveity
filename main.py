def get(i, j):
  if i>0:
    j=i*j
    return get(i-1, j)
  else:
    return j
print(get(int(input("number: ")), 1))
n = int(input())
fact=1
if n == 0 or n == 1:
  print(1)
elif n<0:
  print("invalid")
else:
  while n>0:
    fact *= n
    n =n-1
  print(fact)


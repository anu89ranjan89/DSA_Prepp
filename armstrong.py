n = int(input())
og =n
count= len(str(n))
arm = 0
if n <0:
  print("invalid")
else:
  while n>0:
    last = n %10
    arm += last**count
    n =n//10
  if arm == og:
    print("YES")
  else:
    print("NO")
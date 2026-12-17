n = int(input())
count = 0
p = abs(n)
if p == 0 or p <= 9:
  print(1)
else:
  while p>0:
    p = p//10
    count +=1
  print(count)

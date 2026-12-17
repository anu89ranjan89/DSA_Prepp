n = int(input())
og = n
n =abs(n)
rev = 0
while n>0:
  last = n % 10
  rev = rev*10 + last
  n = n//10
if (rev==og):
  print("yes")
else:
  print("no")
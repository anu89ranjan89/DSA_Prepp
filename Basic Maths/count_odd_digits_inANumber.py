n = int(input())
count = 0
n = abs(n)
while n>0:
  rem = n%10
  if rem%2 != 0:
    count += 1
  n = n//10
print(count)

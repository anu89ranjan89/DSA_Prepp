# return the largest digit in a number

n = int(input())
n = abs(n)
largest = 0
while n>0:
  last=n%10
  if last >= largest:
    largest= last
  n=n//10
print(largest) 
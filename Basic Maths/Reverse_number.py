n = int(input())
sign =-1 if n<0 else 1
n = abs(n)
rev =0
while n>0:
  last = n % 10
  rev = rev*10 + last
  n = n // 10
print(rev*sign)




# what about 990?

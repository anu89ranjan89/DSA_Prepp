#You are given an integer n. You need to check if the number is prime or not. Return true if it is a prime number, otherwise return false.

n = int(input())
div_sum = 1
if n <= 1:
  print("invalid")
else:
  for i in range(2,int(n**0.5)+1):
    if n % i == 0:
      div_sum += i
      p = n //i
      if p !=i:
        div_sum += p
  print(div_sum == n)
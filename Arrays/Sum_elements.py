#Given an array arr of size n, the task is to find the sum of all the elements in the array.

arr = list(map(int,input().split()))
n = len(arr)
summ = 0
for num in arr:
  summ += num
print(summ)
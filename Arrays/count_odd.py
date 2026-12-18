#Given an array of n elements. The task is to return the count of the number of odd numbers in the array.

arr = list(map(int,input().split()))
n = len(arr)
cnt= 0
for num in arr:
  if num%2 != 0:
    cnt += 1
print(cnt)
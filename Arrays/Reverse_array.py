#Given an array arr of n elements. The task is to reverse the given array. The reversal of array should be inplace.

arr = list(map(int,input().split()))
n = len(arr)
lst = []
for i in range(n-1,-1,-1):
  lst.append(arr[i])
print(lst)
#Given an array arr of size n, the task is to check if the given array is sorted in (ascending / Increasing / Non-decreasing) order. If the array is sorted then return True, else return False.

arr = list(map(int,input().split()))
n = len(arr)
first = arr[0]
is_sorted = True
for i in range(1,n):
  if arr[i]< first:
    is_sorted = False
    break
  else:
    first =arr[i]
print(is_sorted)
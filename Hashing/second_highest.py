#Given an array of n integers, find the second most frequent element in it.
#If there are multiple elements that appear second most frequent times, find the smallest of them.
#If second most frequent element does not exist return -1.

nums =list(map(int,input().split()))
freq = {}
for i in nums:
  if i in freq:
    freq[i] += 1
  else:
    freq[i]=1
highest_frequency = max(freq.values())

second_highest_frequency = max(
    (count for count in freq.values() if count < highest_frequency),
    default=None
)

if second_highest_frequency is None:
    print(-1)
else:
    second_most = max(
        num for num, count in freq.items()
        if count == second_highest_frequency
    )
    print(second_most)
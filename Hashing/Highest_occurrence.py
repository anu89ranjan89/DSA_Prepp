#Given an array nums of n integers, find the most frequent element in it i.e., the element that occurs the maximum number of times. If there are multiple elements that appear a maximum number of times, find the smallest of them.

nums =list(map(int,input().split()))
freq = {}
for i in nums:
  if i in freq:
    freq[i] += 1
  else:
    freq[i]=1


highest_frequency = max(freq.values())
max_freq = max(num for num, count in freq.items() if count == highest_frequency)
print(max_freq)
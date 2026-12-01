import heapq
from collections import Counter

with open("input.txt") as f:
    nums = [int(line.strip()) for line in f]
    freq = Counter(nums)

    nums = [(freq[k], k) for k in freq]
    heapq.heapify(nums)

    res = 1
    for i in range(3):
        num = heapq.heappop(nums)[1]
        res *= num

    print(res)

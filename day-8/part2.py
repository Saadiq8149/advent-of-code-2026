from math import isqrt

with open("input.txt") as f:
    lines = [line.strip().split(":")[-1].strip() for line in f]

seed = lines[0]
start = int(lines[1]) + 100_000_000_000_000
length = int(lines[2])

password = seed

l = len(seed)


def recurse(p):
    if p <= l:
        return seed[p - 1]

    n = (isqrt(8 * (p - l) - 7) + 1) // 2
    pos = p - (n * (n - 1) // 2) - l

    return recurse(2 * n - pos)


for p in range(start, start + length):
    print(recurse(p), end="")
print()

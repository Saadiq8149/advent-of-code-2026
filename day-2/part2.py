from collections import Counter

mapping = {c: i + 1 for i, c in enumerate("roygbv")}


def dist(curr, next):
    if curr == next:
        return 6
    elif mapping[curr] > mapping[next]:
        return 6 - (mapping[curr] - mapping[next])
    else:
        return mapping[next] - mapping[curr]


with open("input.txt") as f:
    program = f.read().strip("\n")
    freq = Counter(program)

    curr = "r"
    rearranged = ""
    have = len(program)
    while have:
        maxDist = max(freq, key=lambda x: dist(curr, x))
        rearranged += maxDist * freq[maxDist]
        have -= freq[maxDist]
        del freq[maxDist]
        curr = maxDist

curr, steps = "r", 0
for i in rearranged.strip():
    steps += dist(curr, i)
    curr = i

print(steps)

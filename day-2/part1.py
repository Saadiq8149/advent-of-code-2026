mapping = {c: i + 1 for i, c in enumerate("roygbv")}

with open("input.txt") as f:
    program = f.read()

    curr, steps = "r", 0
    for i in program.strip():
        next = mapping[i]
        if next == mapping[curr]:
            steps += 6
        elif next > mapping[curr]:
            steps += next - mapping[curr]
        else:
            steps += 6 - (mapping[curr] - next)
        curr = i

    print(steps)

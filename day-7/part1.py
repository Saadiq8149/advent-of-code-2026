map = {}

with open("input.txt") as f:
    lines = [line.strip("\n") for line in f]

prev_len = len(map)
while True:
    for line in lines:
        x = line.strip("\n").split(" ")
        if x[2] == "at":
            map[x[0]] = (int(x[-1].split(",")[0]), int(x[-1].split(",")[1]))
        elif x[2] == "between":
            try:
                a, b = x[-3], x[-1]
                map[x[0]] = ((map[a][0] + map[b][0]) / 2, (map[a][1] + map[b][1]) / 2)
            except:
                pass
        else:
            try:
                a, b = int(x[2].split(",")[0]), int(x[2].split(",")[1])
                c = x[-1]
                map[x[0]] = (map[c][0] + a, map[c][1] + b)
            except:
                pass
    if prev_len == len(map):
        break

    prev_len = len(map)

print(map["SHOVEL"])

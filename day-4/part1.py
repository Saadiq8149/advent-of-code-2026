with open("input.txt") as f:
    instructions = [l.strip() for l in f]

    res = 0

    for i in instructions:
        for w in range(1, len(i)+1):
            stop = False
            seen = {k: set() for k in range(w)}
            for l in range(0, len(i), w):
                wrong = False
                r = l + w - 1
                for j, c in (enumerate(i[l:r+1])):
                    if c == "?":
                        continue
                    if c not in seen[j] and len(seen[j]) > 0:
                        wrong = True
                        break
                    seen[j].add(c)
                if wrong:
                    break
            else:
                res += w
                stop = True
            if stop:
                break
    print(res)

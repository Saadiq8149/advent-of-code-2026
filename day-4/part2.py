with open("input.txt") as f:
    barcode = "".join([l.strip() for l in f])

    for w in range(1, len(barcode)+1):
        stop = False
        seen = {k: set() for k in range(w)}
        for l in range(0, len(barcode), w):
            wrong = False
            r = l + w - 1
            for j, c in (enumerate(barcode[l:r+1])):
                if c == "?":
                    continue
                if c not in seen[j] and len(seen[j]) > 0:
                    wrong = True
                    break
                seen[j].add(c)
            if wrong:
                break
        else:
            print(w)
            stop = True
        if stop:
            break

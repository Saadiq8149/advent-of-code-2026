def microwave(current, button):
    res = ""
    if button[0] == "*":
        res = int(current) * int(button[1:])
    elif button[0] == "/":
        res = int(current) // int(button[1:])
    elif button[0] == "o":
        res = oct(int(current))[2:]
    elif button[0] == "b":
        if len(current) == 1 or current == "0":
            res = 0
        else:
            res = current[0 : len(current) - 1]
    elif "->" in button:
        a, b = button.split("->")
        res = current.replace(a, b)
    else:
        if current == "0":
            res = button
        else:
            res = current + button

    if len(str(res)) > 4:
        return current
    return str(res)


with open("input.txt") as f:
    buttons = [x.strip("[]") for x in f.read().strip("\n").split(" ")]

    seen = set()
    seen.add(0)

    prev_seen = len(seen)
    while True:
        new = []
        for s in seen:
            for b in buttons:
                new.append(int(microwave(str(s), b)))

        for n in new:
            seen.add(n)
        if len(seen) == prev_seen:
            break
        prev_seen = len(seen)

    print(sum(seen))

with open("input.txt") as f:
    grid = [c.strip("\n") for c in f]
    squares = 0

    ROWS, COLS = len(grid), len(grid[0])

    for r in range(ROWS):
        for c in range(COLS-1):
            if grid[r][c] == ".":
                continue

            for i in range(c+1, COLS):
                if grid[r][i] == ".":
                    continue
                nr = r + i - c
                if nr >= ROWS:
                    break
                if grid[nr][c] == "#" and grid[nr][i] == "#":
                    squares += 1

    print(squares)

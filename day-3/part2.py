with open("input.txt") as f:
    grid = [c.strip("\n") for c in f]
    squares = 0

    ROWS, COLS = len(grid), len(grid[0])

    for r in range(ROWS):
        for c in range(COLS-1):
            if grid[r][c] == ".":
                continue

            for nr in range(r, ROWS):
                for nc in range(c+1, COLS):
                    if grid[nr][nc] == ".":
                        continue
                    dr = nr - r
                    dc = nc - c
                    if r + dc >= ROWS or nr+dc >= ROWS or c-dr < 0 or nc-dr < 0:
                        break

                    if grid[r+dc][c-dr] == "#" and grid[nr+dc][nc-dr] == "#":
                        squares += 1


    print(squares)

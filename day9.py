contents = ""
with open("day9.txt") as f:
    contents = f.read()

grid = contents.split("\n")
grid = [list(w) for w in grid]
print(contents)

changed = True
while changed:
    changed = False
    for r in range(len(grid)):
        for c in range(len(grid[r])):
            if grid[r][c] != ".":
                continue
            
            # 0 is placeholder
            # 1 is connection
            # -1 is obstruction
            top = 0
            left = 0
            right = 0
            bot = 0

            if r == 0 or grid[r-1][c] in "#LJ-":
                top = -1
            elif grid[r-1][c] != ".":
                top = 1

            if r == len(grid)-1 or grid[r+1][c] in "#F7-":
                bot = -1
            elif grid[r+1][c] != ".":
                bot = 1
            
            if c == 0 or grid[r][c-1] in "#7J|":
                left = -1
            elif grid[r][c-1] != ".":
                left = 1

            if c == len(grid[r])-1 or grid[r][c+1] in "#FL|":
                right = -1
            elif grid[r][c+1] != ".":
                right = 1

            if top == -1:
                if left == -1:
                    grid[r][c] = "F"
                    changed = True
                elif right == -1:
                    grid[r][c] = "7"
                    changed = True
                elif bot == -1:
                    grid[r][c] = "-"
                    changed = True
            elif bot == -1:
                if left == -1:
                    grid[r][c] = "L"
                    changed = True
                elif right == -1:
                    grid[r][c] = "J"
                    changed = True
            elif left == -1 and right == -1:
                grid[r][c] = "|"
                changed = True

            if top == 1:
                if left == 1:
                    grid[r][c] = "J"
                    changed = True
                elif right == 1:
                    grid[r][c] = "L"
                    changed = True
                elif bot == 1:
                    grid[r][c] = "|"
                    changed = True
            elif bot == 1:
                if left == 1:
                    grid[r][c] = "7"
                    changed = True
                elif right == 1:
                    grid[r][c] = "F"
                    changed = True
            elif left == 1 and right == 1:
                grid[r][c] = "-"
                changed = True

grid = ["".join(w) for w in grid]

mults = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}

time = 0
for r in range(len(grid)):
    for c in range(len(grid[r])):
        if grid[r][c] not in ".#":
            time += ((r+1) + 1000*c) * mults[grid[r][c]]

print(time)


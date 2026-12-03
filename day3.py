contents = ""
with open("day3.txt") as f:
    contents = f.read()
l = contents.split()

sq = 0
d1_sq = 0
for r in range(len(l)):
    for c, col in enumerate(l[r]):
        if col == "#":
            y = 1
            while y+c < len(l[r]) and r+y < len(l):
                z = 0
                while c-z > -1 and r+z+y < len(l):
                    if l[r+z][c+y] == "#" and l[r+z+y][c-z+y] == "#" and l[r+y][c-z] == "#":
                        sq += 1
                        if z == 0:
                            d1_sq += 1
                    z+=1
                y += 1
print(d1_sq)
print(sq)
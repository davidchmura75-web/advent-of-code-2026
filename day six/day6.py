import numpy as np


def find_val(targets, dic, last):
    for i in dic.items():
        if i[0] != last:
            in_it = True
            for a in targets:
                if a not in i[1]:
                    in_it = False
            if in_it:
                val = i[0]
                t = []
                for x in i[1]:
                    if x not in targets:
                        t.append(x)
                return (val, t)



contents = ""
with open("day6.txt") as f:
    contents = f.read().split("\n")


# print(contents)

connections = {}

for row in contents:
    base = int(row.split("-")[0])
    cores = list(row.split("-")[1].split(","))
    cores = [int(c) for c in cores]
    # print(base)
    # print(cores)
    for c in cores:
        if base not in connections:
            connections[base] = [c]
        else:
            connections[base].append(c)

        if c not in connections:
            connections[c] = [base]
        else:
            connections[c].append(base)

# print(connections)
cons = dict(sorted(connections.items(), key=lambda item: len(item[1])))
# print(cons)

diag = [next(iter(cons.keys()))]
last = diag[0]
values = cons[diag[0]]
while True:
    result = find_val(values, cons, last)
    last = result[0]
    values = result[1]
    diag.append(last)
    if len(values) == 0:
        break

print(diag)
print(diag[len(diag)//2])

# fill in grid off of one diagonal
grid = [[-1 for x in range(len(diag))] for y in range(len(diag))]
for i in range(len(diag)):
    grid[i][i] = diag[i]
    # print(grid[i])



for i in range(len(diag)-1):
    if i > 0:

        grid[i+1][i] = find_val((grid[i][i], grid[i+1][i+1], grid[i+1][i-1]), cons, -1)[0]

    else:

        grid[i+1][i] = find_val((grid[i][i], grid[i+1][i+1]), cons, -1)[0]

    
    adjacents = cons[grid[i+1][i]]
    adjacents.remove(grid[i][i])
    adjacents.remove(grid[i+1][i+1])
    if i > 0:
        adjacents.remove(grid[i+1][i-1])

    if i != len(diag)-2:
        grid[i+2][i] = adjacents[0]

    # for i in range(len(diag)):
    #     print(grid[i])
    # print("_____________________________________________________________________________________________")



for i in range(len(diag)-1):
    if i > 0:

        grid[i][i+1] = find_val((grid[i][i], grid[i+1][i+1], grid[i-1][i+1]), cons, -1)[0]

    else:

        grid[i][i+1] = find_val((grid[i][i], grid[i+1][i+1]), cons, -1)[0]

    
    adjacents = cons[grid[i][i+1]]
    adjacents.remove(grid[i][i])
    adjacents.remove(grid[i+1][i+1])
    if i > 0:
        adjacents.remove(grid[i-1][i+1])

    if i != len(diag)-2:
        grid[i][i+2] = adjacents[0]

    # for i in range(len(diag)):
    #     print(grid[i])
    # print("_____________________________________________________________________________________________")



n = 3
while n < len(diag)-1:
    for i in range(len(diag)-n):
        
        grid[i][i+n] = find_val((grid[i][i+n-1], grid[i+1][i+n]), cons, grid[i+1][i+n-1])[0]
        grid[i+n][i] = find_val((grid[i+n-1][i], grid[i+n][i+1]), cons, grid[i+n-1][i+1])[0]
        # if n < 8:
        #     print(f"ADDED: {grid[i][i+n]} - - - - - - - -")
        #     print(f"{(grid[i][i+n-1], grid[i+1][i+n])} - Help help help help")
        #     print(f"{grid[i+1][i+n-1]} - help pls should NOT be this number I think")

    # for i in range(len(diag)):
    #     print(grid[i])
    # print("_____________________________________________________________________________________________")
    
    n+=1

c1 = (47, 30)
c2 = (29, 59)
c3 = (56, 35)

# a - b
d31 = (c3[0] - c1[0], c3[1] - c1[1])
d21 = (c2[0] - c1[0], c2[1] - c1[1])
d32 = (c3[0] - c2[0], c3[1] - c2[1])

print(d31)
print(d32)
print(d21)

grid = np.array(grid)
aligned = False

for i in range(4):
    pos1 = (int(np.where(grid == 1)[0][0]), int(np.where(grid == 1)[1][0]))
    pos2 = (int(np.where(grid == 2)[0][0]), int(np.where(grid == 2)[1][0]))
    pos3 = (int(np.where(grid == 3)[0][0]), int(np.where(grid == 3)[1][0]))

    ad31 = (pos3[0] - pos1[0], pos3[1] - pos1[1])
    ad32 = (pos3[0] - pos2[0], pos3[1] - pos2[1])
    ad21 = (pos2[0] - pos1[0], pos2[1] - pos1[1])

    print(pos1)
    print(pos2)
    print(pos3)


    if d31 == ad31 and d32 == ad32 and d21 == ad21:
        aligned = True
        break
    else:
        grid = np.rot90(grid)

print(aligned)
np.savetxt("testfile.txt", grid, delimiter=", ", fmt="%d")
print(int(np.where(grid == 1)[0][0]), int(np.where(grid == 1)[1][0]))
print(int(np.where(grid == 2026)[0][0]), int(np.where(grid == 2026)[1][0]))

# welp +20, +26 is diff????

# Find the distance from a known light, like 1 or something




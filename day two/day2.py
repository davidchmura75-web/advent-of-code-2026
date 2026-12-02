contents = ""
with open("day2.txt") as f:
    contents = f.read()
l = contents
template = "roygbvroygbv"
pos = 0
moves = 0
for i in l:
    move = template[pos+1:].index(i)+1
    moves += move
    pos += move
    pos = pos % 6

print(moves)

# part 2
l2 = list(l)
pos = 0
moves = 0

order = ""

while len(l2) > 0:
    options = set(l2)
    max_move = 0
    max_col = ""
    for o in options:
        move = template[pos+1:].index(o)+1
        if move > max_move:
            max_move = move
            max_col = o
    moves += (max_move)

    pos += max_move
    pos = pos % 6

    l2.remove(max_col)
    order += max_col

print(moves)
print(order)

# ALSO part 2 but INFINITELY more optimal
# Holy moly man
# This is so crazy
print(6 * len(l) - 5)
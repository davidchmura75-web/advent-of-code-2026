contents = ""
with open("day4.txt") as f:
    contents = f.read()
l = contents.split()
inst = 0

for r in l:
    n = 1
    spots = []
    while n < len(r):
        spots = ["?"] * n
        broke = False
        for c, ch in enumerate(r):
            if ch != "?":
                if spots[c % n] == "?":
                    spots[c % n] = ch
                elif spots[c % n] != ch:
                    broke = True
                    break
        if not broke:
            break
        n += 1
    inst += n
print(inst)


# day 2 they cooked me solution :sob:


nl = "".join(l)
inst = 0
n = 1
spots = []
while n < len(nl):
    spots = ["?"] * n
    broke = False
    for c, ch in enumerate(nl):
        if ch != "?":
            if spots[c % n] == "?":
                spots[c % n] = ch
            elif spots[c % n] != ch:
                broke = True
                break
    if not broke:
        break
    n += 1
inst = n
print(inst)



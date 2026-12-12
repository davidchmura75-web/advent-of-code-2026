contents = ""
with open("day11.txt") as f:
    contents = f.read()
instructions = contents.split("\n")

print(instructions)

acc = 2026

for inst in instructions:
    inst = inst.split(" ")
    i = inst[2:]

    run = False
    if "if" in i:
        if i[4] == "acc":
            if i[5] == "<":
                run = acc < int(i[6])
            elif i[5] == ">":
                run = acc > int(i[6])
        else:
            if i[5] == "<":
                run = int(i[4]) < acc
            elif i[5] == ">":
                run = int(i[4]) > acc



        print(i)
    else:
        run = True
    
    if run:
        if i[0] == "acc":
            if i[1] == "+":
                acc = acc + int(i[2])
            elif i[1] == "-":
                acc = acc - int(i[2])
        else:
            if i[1] == "+":
                acc = acc + int(i[0])
            elif i[1] == "-":
                acc = int(i[0]) - acc

print(acc)

# yeah no maybe later me



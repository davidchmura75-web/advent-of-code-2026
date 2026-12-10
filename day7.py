import bisect

contents = ""
with open("day7.txt") as f:
    contents = f.read()


instructs = contents.split("\n")
instructs = [i.split(" ") for i in instructs]
instructs.sort(key = lambda x: x[0])
targets=[]

# print(instructs)
locs = {}

def find_location(target, instructions):
    x = 0
    y = 0

    print(target)

    if target in locs:
        return locs[target]

    first_col = [x[0] for x in instructions]
    inst = bisect.bisect_left(first_col, target)

    task = instructions[inst]

    if "at" in task:
        x = int(task[3].split(",")[0])
        y = int(task[3].split(",")[1])
    elif "from" in task:
        x_d = task[2].split(",")[0]
        if x_d[0] == "+":
            x_d = int(x_d[1:])
        else:
            x_d = int(x_d)

        y_d = task[2].split(",")[1]
        if y_d[0] == "+":
            y_d = int(y_d[1:])
        else:
            y_d = int(y_d)
        
        x = find_location(task[4], instructs)[0] + x_d
        y = find_location(task[4], instructs)[1] + y_d

    elif "between" in task:
        x = (find_location(task[3], instructs)[0] + find_location(task[5], instructs)[0])/2
        y = (find_location(task[3], instructs)[1] + find_location(task[5], instructs)[1])/2

    locs[target] = (x,y)
    return (x,y)

print(find_location("SHOVEL", instructs))
# ^ part 1 ^

# fml fml fml fml fml fml
new_instructs = []
# maybe make all forms of the instructions and do duplicate handling??

# keep list of all the past targets and if one shows up twice, cut off the branch??? like if there are 2 A's


# print(find_location("X", instructs))



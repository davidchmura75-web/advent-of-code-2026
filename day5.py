contents = ""
with open("day5_sample.txt") as f:
    contents = f.read()
l = str(contents)
l = l.replace("]", "")
buttons = l.split("[")[1:]
buttons.append("")
print(buttons)
s = 0

num = 0
nums = []

instructions = []
for i in buttons:
    for j in buttons:
        for k in buttons:
            instructions.append([i,j,k])

for rules in instructions:
    num = 0
    for i in rules:
        i = str(i)
        num = int(num)
        if i == "":
            pass
        elif str(i) in "123456789":
            if num == 0:
                num = int(i)
            else:
                num = str(num) + str(i)
        elif "*" in i:
            num *= int(i[1])
        elif "/" in i:
            num = int(num) // int(i[1])
        elif "->" in i:
            num = str(num)
            num = num.replace(i[0], i[3])
        elif "oct" == i:
            num = oct(int(num))[2:]
        elif "bksp" == i:
            num = str(num)[0:len(str(num))-1]
            if num == "":
                num = 0
    if int(num) not in nums and len(str(num)) < 5:
        nums.append(int(num))

print(sorted(nums))
print(sum(nums))


# yo part 2 looks impossible ngl
# I kinda stupid


# I REALLY want to brute force ts

# but like that is kinda stupid




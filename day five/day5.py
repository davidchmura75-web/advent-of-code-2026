contents = ""
with open("day5.txt") as f:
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

nums = [0]
active_nums = [0]
next_active = []
r = 0
buttons.remove("")

while len(active_nums) > 0:
    print(r)
    next_active = []
    for num in active_nums:
        for i in buttons:
            i = str(i)
            num = int(num)
            new_num = 0
            if str(i) in "123456789":
                if num == 0:
                    new_num = int(i)
                else:
                    new_num = str(num) + str(i)
            elif "*" in i:
                new_num = num * int(i[1])
            elif "/" in i:
                new_num = int(num) // int(i[1])
            elif "->" in i:
                new_num = str(num)
                new_num = new_num.replace(i[0], i[3])
            elif "oct" == i:
                new_num = int(oct(int(num))[2:])
            elif "bksp" == i:
                new_num = str(num)[0:len(str(num))-1]
                if new_num == "":
                    new_num = 0
            new_num = int(new_num)
            if (len(str(new_num)) < 5) and (new_num not in nums):
                next_active.append(int(new_num))
                nums.append(int(new_num))
    active_nums = next_active
    r+=1
print(sum(nums))


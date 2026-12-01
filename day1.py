contents = ""
with open("day1.txt") as f:
    contents = f.read()
listy = contents.split()
for i in range(len(listy)):
    listy[i] = int(listy[i])

commons = sorted(listy, key = lambda x : listy.count(x))
commons.reverse()
nums = []
for c in commons:
    if len(nums) == 0:
        nums = [c]
    else:
        if nums[-1] != c:
            nums.append(c)
print(nums[0] * nums[1] * nums[2])

nums.reverse()
print(nums[0] * nums[1] * nums[2])





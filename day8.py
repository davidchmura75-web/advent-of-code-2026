import math


contents = ""
with open("day8_sample.txt") as f:
    contents = f.read()


print(contents)
rows = contents.split("\n")
seed = rows[0].split(" ")[1]
start = int(rows[1].split(" ")[2])
end = int(rows[2].split(" ")[2])
print(seed)
print(start)
print(end)

s = seed
n = 1
# the 67 is there for funzies and serves ZERO purpose except to illustrate that I am an immature child.
while len(s) < (start + end + 67):
    s += s[n-1:n+n-1][::-1]
    n+=1

print(s[start-1:start+end-1])

start += 100000000000000


# this dumbass really tried adding on one superjillion and calling it a day - AND HE DID THAT SHIT

# AND HE DID THAT SHIT

# HES THE GOAT DONT EVER DISS MY MANS AGAIN
def char_at(pos, seed):
    s = len(seed)
    p = pos


    if pos < s:
        return seed[pos-1]
    

    n = (-1/2.0) + ((1 - 8*s + 8*p)**0.5)/2

    h_n = math.ceil(n)
    end = 0.5 * (h_n**2) + 0.5*h_n + s 
    j = end - pos
    next_pos = int(h_n+j)

    # print("------")
    # print(pos)
    # print(h_n)
    # print(j)
    # print(next_pos)

    return char_at(next_pos, seed)

password = ""
for i in range(start-1, start+end-1):
    password += char_at(i+1, seed)
print(password)
# abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccdeacbedeaccdceacbedeacc
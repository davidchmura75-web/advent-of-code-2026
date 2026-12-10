contents = ""
with open("day8.txt") as f:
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


# this dumbass really tried adding on one superjillion and calling it a day



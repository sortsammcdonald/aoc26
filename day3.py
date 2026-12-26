# define what a square is
#


ch = "#"
with open("day3_ex.txt") as f:
    lines = f.read().splitlines()

for line in lines:
    first = line.find(ch)
    if first == -1:
        continue
    last = line.find(ch, first + 1)
    if last == -1:
        continue
    horiz = last - first + 1
    print(horiz)

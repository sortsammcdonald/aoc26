from collections import Counter
from math import prod

with open("input.txt", "r") as f:
    counts = Counter(line.strip() for line in f)
#    print(counts[0])    
    
sorted_items = sorted(counts.items(), key=lambda item: item[1], reverse=True)


# print(sorted_items)

last_three = sorted_items[-3:]

total = prod(int(last_three[i][0]) for i in range(3))

print(total)

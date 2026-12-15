from collections import Counter
from math import prod

with open("input.txt", "r") as f:
    counts = Counter(line.strip() for line in f)
#    print(counts[0])    
    
total = prod(int(k) for k, _ in counts.most_common()[-3:])

print(total)

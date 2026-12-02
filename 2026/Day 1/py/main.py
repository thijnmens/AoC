import math
from typing import Dict

# Read File
with open("input.txt") as f:
    data = [int(i) for i in f.readlines()]

count: Dict[int, int] = {}

# Count how many times each number is in the list
for i in data:
    if count.keys().__contains__(i):
        count[i] += 1
    else:
        count[i] = 1

# Multiply the values of the 3 highest keys
sorted_data = sorted(count.items(), key=lambda item: item[1])
answer = math.prod(t[0] for t in sorted_data[-3:])

print(answer)

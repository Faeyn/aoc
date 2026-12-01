from collections import defaultdict
from pathlib import Path

f = open(Path(__file__).parent / ".input/day01")
data = f.read()
f.close()
data = data.splitlines()

id_count = defaultdict(lambda: 0)

for id in data:
    id_count[id] += 1

id_sorted = sorted(id_count.items(), key=lambda x: x[1])

part_1 = 1
for id, amt in id_sorted[-3:]:
    part_1 *= int(id)

print(part_1)

part_2 = 1
for id, amt in id_sorted[:3]:
    part_2 *= int(id)

print(part_2)

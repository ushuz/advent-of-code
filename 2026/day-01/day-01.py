s = """
57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76
"""

s = open("input.txt").read()

import collections

d1 = collections.Counter()
for line in s.strip().split("\n"):
    d1[line] += 1

r1 = 1
for id, _ in d1.most_common()[:3]:
    r1 *= int(id)

print(r1)

r2 = 1
for id, _ in d1.most_common()[-3:]:
    r2 *= int(id)

print(r2)

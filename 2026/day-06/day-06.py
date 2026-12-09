import collections

s = """
7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3
"""

s = open("input.txt").read()

nodes = collections.defaultdict(set)

for l in s.strip().splitlines():
    a, b = l.split("-")
    for x in b.split(","):
        nodes[a].add(x)
        nodes[x].add(a)

inner = nodes
while len(inner) > 1:
    # find corners that only has two connections
    corners = {k for k, v in inner.items() if len(v) == 2}
    # print(corners)

    # find all edges that has three connections
    edges = {k for k, v in inner.items() if len(v) == 3}
    # print(edges)

    # remaining nodes are the inner grid after stripping outer corners and edges
    inner = {k: (v - corners - edges) for k, v in inner.items() if k not in corners and k not in edges}
    print(len(inner))

print(inner)

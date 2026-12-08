s = """
A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B
"""

s = open("input.txt").read()

instructions = dict()
for l in s.strip().splitlines():
    loc, ins = l.split(" is ")
    instructions[loc] = ins

coordinates: dict[str, tuple[int, int]] = dict()

# first pass, save all known coordinates
for loc, ins in instructions.items():
    if "at " not in ins: continue
    coords = ins.replace("at ", "")
    x, y = map(int, coords.split(","))
    coordinates[loc] = (x, y)


def resolve(loc) -> tuple[int, int]:
    if loc in coordinates: return coordinates[loc]
    ins = instructions[loc]
    if " from " in ins:
        offsets, from_ = ins.split(" from ")
        dx, dy = map(int, offsets.split(","))
        x, y = resolve(from_)
        coordinates[loc] = (x + dx, y + dy)
        return coordinates[loc]
    if "between " in ins:
        loc1, loc2 = ins[len("between "):].split(" and ")
        x1, y1 = resolve(loc1)
        x2, y2 = resolve(loc2)
        coordinates[loc] = ((x1 + x2) // 2, (y1 + y2) // 2)
        return coordinates[loc]
    raise ValueError(f"Cannot resolve location: {loc}")

print(resolve("SHOVEL"))

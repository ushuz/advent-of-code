import collections

s = """
###################
#@#...#@....#@....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################

#########################
#@..#.#@....#@..#.#@....#
#.###.#.#####.#.#.#####.#
#.....#.#...#.#.#.#.#...#
#####.#.#.###.###.#.#.###
#....S#....S#....S#....S#
#########################

#########################
#@..#...#@....#.#@......#
#.#.#.#.#.#####.#.#.#####
#.#...#.#.#.....#.#.....#
#.#######.#.###.#.#####.#
#...#...#.#...#.#.#...#.#
#.#.#.###.###.#.#.###.#.#
#.#....S#.....#S#...#..S#
#########################
"""

s = open("input.txt").read()

regions = [r.strip().splitlines() for r in s.strip().split("\n\n")]

mul = 1

for region in regions:
    w, h = len(region[0]), len(region)

    # find subdivisions based on shelter positions
    subdivs = []
    left = 0
    y = h - 2
    for x, ch in enumerate(region[y]):
        if ch != "S": continue
        print(f"shelter found at ({y}, {x})")
        subdiv = [row[left+1:x+1] for row in region[1:-1]]
        # for line in subdiv: print(line)
        # print()
        subdivs.append(subdiv)
        left = x + 1

    # (y, x)
    BACKTRACK_DIRECTIONS = {
        "U": (1, 0), "D": (-1, 0),
        "L": (0, 1), "R": (0, -1)
    }

    def move(subdiv):
        dw, dh = len(subdiv[0]), len(subdiv)
        # start from shelter at (y, x), backtrack to find robot at (0, 0)
        y, x = dh - 1, dw - 1
        connections = {(y, x): (None, None)}
        visited = {(y, x)}
        q = collections.deque([(y, x)])
        while q:
            y, x = q.popleft()
            if (y, x) == (0, 0):
                dirs = []
                cy, cx = 0, 0
                while (cy, cx) != (dh - 1, dw - 1):
                    direction, (py, px) = connections[(cy, cx)]
                    dirs.append(direction)
                    cy, cx = py, px
                return "".join(dirs)
            for direction, (dy, dx) in BACKTRACK_DIRECTIONS.items():
                ny, nx = y + dy, x + dx
                if 0 <= ny < dh and 0 <= nx < dw and subdiv[ny][nx] != "#" and (ny, nx) not in visited:
                    # print(f"moving {direction} from ({ny}, {nx}) to ({y}, {x})")
                    connections[(ny, nx)] = direction, (y, x)
                    visited.add((ny, nx))
                    q.append((ny, nx))
        # no path found
        return None

    sum_ = 0
    for subdiv in subdivs:
        instructions = move(subdiv)
        print(f"instructions for subdiv: {instructions}")
        sum_ += len(instructions)
    print(f"sum for region: {sum_}", end="\n\n")

    mul *= sum_

print(mul)

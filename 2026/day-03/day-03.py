def count_squares_aligned(g):
    n = 0
    for y, row in enumerate(g):
        for x, cell in enumerate(row):
            # print(f"{y=}, {x=}, {cell=}")
            if cell != '#': continue
            # max edge length is limited by distance to bottom and right edges
            max_edge = min(len(g) - y, len(row) - x)
            # check three other corners for a square within max edge length
            for l in range(1, max_edge):
                if g[y + l][x] == '#' and g[y][x + l] == '#' and g[y + l][x + l] == '#':
                    n += 1
    return n

def count_squares_rotated(g):
    n = 0
    for y, row in enumerate(g):
        for x, cell in enumerate(row):
            if cell != '#': continue
            # use current cell (x, y) as top-left corner
            # find another top-right corner in down-right direction
            for ny in range(y + 1, len(g)):
                for nx in range(x + 1, len(row)):
                    if g[ny][nx] != '#': continue
                    # found a potential top-right corner at (nx, ny)
                    # check bottom-left and bottom-right corners and see if they form a square
                    dx = abs(nx - x)
                    dy = abs(ny - y)
                    # infer bottom-left and bottom-right corners coordinates
                    blx, bly = x - dy, y + dx
                    brx, bry = nx - dy, ny + dx
                    # skip if any of the inferred corners are out of bounds
                    if not (0 <= blx < len(row) and 0 <= bly < len(g) and 0 <= brx < len(row) and 0 <= bry < len(g)):
                        continue
                    # check if the inferred corners are also '#'
                    if g[bly][blx] == '#' and g[bry][brx] == '#':
                        n += 1
    return n

def part1(s):
    g = [list(line) for line in s.strip().splitlines()]
    return count_squares_aligned(g)

# 2
print(part1(
"""
.##..
.##.#
.....
#.##.
..##.
"""
))

# 5
print(part1(
"""
#.#.#
.....
#.#.#
.....
#.#.#
"""
))

# 30
print(part1(
"""
#####
#####
#####
#####
#####
"""
))

# part 1 answer
print(part1(open("input.txt").read()))

def part2(s):
    g = [list(line) for line in s.strip().splitlines()]
    return count_squares_aligned(g) + count_squares_rotated(g)

# 5
print(part2(
"""
#.###
.##.#
##.##
.#.#.
.##.#
"""
))

# 6
print(part2(
"""
#..#..#
.......
.......
#..#..#
.......
.......
#..#..#
"""
))

# 196
print(part2(
"""
#######
#######
#######
#######
#######
#######
#######
"""
))

# part 2 answer
print(part2(open("input.txt").read()))

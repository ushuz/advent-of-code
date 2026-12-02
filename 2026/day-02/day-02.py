waypoints = "roygbv"

s = open("input.txt").read()

def travel(program) -> int:
    cursor = 0
    distance = 0
    for instruction in program:
        if instruction not in waypoints[cursor+1:]:
            distance += len(waypoints) - cursor - 1
            cursor = -1
        next_cursor = waypoints.index(instruction, cursor+1)
        distance += (next_cursor - cursor)
        # print(f"{instruction=} {cursor=} {next_cursor=} {distance=}")
        cursor = next_cursor
    return distance

def part1():
    for program in [
        "obbvb",    # 16
        "roygbv",   # 11
        "vbgyor",   # 30
        "vvvvvv",   # 35
        s.strip(),
    ]:
        print(travel(program))

def part2():
    # dis = dict()
    # for a in list(waypoints):
    #     for b in list(waypoints):
    #         dis[(a, b)] = travel(a + b) - travel(a)
    # print(dis)

    def rearrange(program):
        d = dict()
        for instruction in program:
            if instruction not in d:
                d[instruction] = 0
            d[instruction] += 1
        # max distance: travel to the next same color waypoint in "waypoints"
        # second max:   travel to one waypoint before max
        #
        # concolusion:  rearrange the program in "rvbgyo" order would maximize the travel distance
        s = ""
        for color in reversed(waypoints[1:] + waypoints[0]):
            s += color * d.get(color, 0)
        return s

    for program in [
        "rybryb",               # 32
        "vrvbvg",               # 33
        "groovyyoyo",           # 55
        "roygbvroygbvroygbv",   # 103
        s.strip(),
    ]:
        print(travel(rearrange(program)))

part1()
part2()

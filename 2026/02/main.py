
WAYPOINTS = "roygbv"


def parse(name="input.txt"):
    with open(name) as f:
        return list(f.readline().strip())


def process_program(program):

    def dist(curr, goal):
        if goal == curr:
            return len(WAYPOINTS)
        elif goal > curr:
            return goal - curr
        else:
            return len(WAYPOINTS) - (curr - goal)

    index = 0
    total = 0
    for p in program:
        goal = WAYPOINTS.index(p)
        total += dist(index, goal)
        index = goal
    return total


def part1(program):
    return process_program(program)


def part2(program):
    # build the sorted program
    # the longest jump is always to the previous waypoint type
    sort_order = WAYPOINTS[0] + WAYPOINTS[-1:0:-1]
    
    new_program = []
    for p in sort_order:
        new_program.extend([p] * program.count(p))

    return process_program(new_program)


program = parse()
print(part1(program))
print(part2(program))


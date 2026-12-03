
def parse(name="input.txt"):
    forest = set()
    with open(name) as f:
        for x, l in enumerate(f):
            for y, c in enumerate(l):
                if c == "#":
                    forest.add((x, y))
    return forest
    

def part1(forest):
    def find_squares(forest, p, max_x, max_y):
        # find squares with p in the top left
        n = 1
        count = 0
        while p[0] + n <= max_x and p[1] + n <= max_y:
            vertices = [
                (p[0] + n, p[1]),
                (p[0], p[1] + n),
                (p[0] + n, p[1] + n),
            ]
            count += int(all([v in forest for v in vertices]))
            n += 1
        return count

    max_x = max([x[0] for x in forest])
    max_y = max([x[1] for x in forest])

    return sum([find_squares(forest, p, max_x, max_y) for p in forest])


def part2(forest):
    def find_squares(forest, p, max_x, max_y):
        count = 0
        # treat p as the top left point
        # take each other point as vertex 2
        for q in forest:
            if q == p:
                continue
            # only consider vertex 2 in the southeast, and not due south
            # (q south means p isn't top left, vertex 4 (s) would be due west)
            elif q[0] < p[0] or q[1] <= p[1]:
                continue
            dx = q[0] - p[0]
            dy = q[1] - p[1]

            # compute and check the remaining two points
            r = (q[0] + dy, q[1] - dx)
            s = (r[0] - dx, r[1] - dy)
            count += int(r in forest and s in forest)

        return count

    max_x = max([x[0] for x in forest])
    max_y = max([x[1] for x in forest])

    return sum([find_squares(forest, p, max_x, max_y) for p in forest])


forest = parse()
print(part1(forest))
print(part2(forest))

class Point:
    
    def __init__(self, string):
        self.id, rest = string.split(" ", maxsplit=1)
        self.resolved = False
        self.point = None

        self.between = []
        self.neighbor = None
        self.neighbor_dist = None

        if "is at" in rest:
            self.resolved = True
            _, point_str = rest.rsplit(" ",  maxsplit=1)
            self.point = tuple([int(s) for s in point_str.split(",")])
        elif "between" in rest:
            _, a, __, b = rest.rsplit(" ", maxsplit=3)
            self.between = [a.strip(), b.strip()]
        else:
            _, a, __, b = rest.rsplit(" ", maxsplit=3)
            self.neighbor = b.strip()
            self.neighbor_dist = tuple([int(s) for s in a.split(",")])

    def __repr__(self):
        if self.resolved:
            return self.id + " is at " + str(self.point)
        elif self.neighbor:
            return self.id + " is " + str(self.neighbor_dist) + " from " + self.neighbor
        else:
            return self.id + " is between " + " and ".join(self.between)


def parse(name="input.txt"):
    points = {}
    with open(name) as f:
        for l in f:
            p = Point(l)
            points[p.id] = p
    return points


def search(points, target):
    # first, find all the resolved points
    resolved = {id: p for id, p in points.items() if p.resolved}

    # now iterate and solve until the target is solved
    while target not in resolved:
        for id, p in points.items():
            if p.resolved:
                continue
            if p.neighbor and p.neighbor in resolved:
                neighbor = resolved[p.neighbor]
                p.point = (
                    neighbor.point[0] + p.neighbor_dist[0],
                    neighbor.point[1] + p.neighbor_dist[1], 
                )
                p.resolved = True
                resolved[p.id] = p
            elif p.between and all([q in resolved for q in p.between]):
                a, b = resolved[p.between[0]], resolved[p.between[1]]
                p.point = (
                    (a.point[0] + b.point[0]) // 2,
                    (a.point[1] + b.point[1]) // 2,
                )
                p.resolved = True
                resolved[p.id] = p

    return resolved[target].point


def part1(points):
    return search(points, "SHOVEL")


points = parse()
print(part1(points))

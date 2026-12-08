class Node:
    id: int
    neighbors: list[Node]

    def __init__(self, id):
        self.id = id
        self.neighbors = []

    def add_neighbor(self, n: Node):
        self.neighbors.append(n)

    def unvisited_neighbors(self, visited):
        return list(set(self.neighbors) - visited)

    def is_valid_next(self, visited):
        # a node is eligible to be visited if
        # it has one fewer
        return 

    def __repr__(self):
        return str(self.id) + "->" + str([n.id for n in self.neighbors])


def parse(name="input.txt"):
    nodes = {} 
    with open(name) as f:
        for l in f:
            id_str, n_str = l.strip().split("-")
            id = int(id_str)
            if id not in nodes:
                nodes[id] = Node(id)

            for n in [int(n) for n in n_str.split(",")]:
                if n not in nodes:
                    nodes[n] = Node(n)
                neighbor = nodes[n]
                nodes[id].add_neighbor(neighbor)
                neighbor.add_neighbor(nodes[id])
            node = nodes[id]
    return nodes


def part1(lights):
    # first find a corner
    for node in lights.values():
        if len(node.neighbors) == 2:
            start = node

    # now, spiral into the middle
    curr = start
    visited = set([start])
    while len(visited) < len(lights.keys()):
        print(curr)
        visited.add(curr)
        for n in curr.unvisited_neighbors(visited):
            # nodes along the spiral only have two valid neighbors
            if len(n.unvisited_neighbors(visited)) in (1, 2):
                curr = n
            elif len(n.unvisited_neighbors(visited)) == 0:
                return n.id


lights = parse()
print(part1(lights))

from collections import Counter
from math import prod


def parse(name="input.txt"):
    with open(name) as f:
        return [int(l.strip()) for l in f]


def part1(data):
    return prod([n for n, c in Counter(data).most_common(3)])


def part2(data):
    return prod([n for n, c in Counter(data).most_common()[-1:-4:-1]])

data = parse()
print(part1(data))
print(part2(data))
            

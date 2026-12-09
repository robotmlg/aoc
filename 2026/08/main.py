
def parse(name="input.txt"):
    with open(name) as f:
        seed = f.readline().strip().split(" ")[-1]
        start = f.readline().strip().split(" ")[-1]
        length = f.readline().strip().split(" ")[-1]

    return seed, int(start), int(length)


def process(seed, start, length):
    data = str(seed)
    n = 0
    while len(data) < start + length:
        n += 1
        idx = n - 1
        substring = data[idx:idx+n]
        data += substring[::-1]

    return data[start-1:start -1 + length]


def part1(seed, start, legnth):
    return process(seed, start, length)


def part2(seed, start, legnth):
    return process(seed, start+100000000000000, length)

    
seed, start, length = parse()
print(part1(seed, start, length))
print(part2(seed, start, length))

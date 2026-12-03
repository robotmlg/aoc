
def parse(name="input.txt"):
    forest = []
    with open(name) as f:
        for l in f:
            forest.append([c == "#" for c in list(l)])
    return forest


def find_squares(forest, i, j):
    # find squares with i,j in the top left
    n = 1
    count = 0
    while i + n < len(forest) and j + n < len(forest[i]):
        count += int(forest[i][j] and forest[i+n][j] and forest[i][j+n] and forest[i+n][j+n])
        n += 1
    return count
    

def part1(forest):
    total = 0
    for i in range(len(forest)):
        for j in range(len(forest[i])):
            if forest[i][j]:
                total += find_squares(forest, i, j)
                
    return total


forest = parse()
print(part1(forest))

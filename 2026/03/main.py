
def parse(name="input.txt"):
    forest = []
    with open(name) as f:
        for l in f:
            forest.append([c == "#" for c in list(l)])
    return forest
    

def part1(forest):
    def find_squares(forest, i, j):
        # find squares with i,j in the top left
        n = 1
        count = 0
        while i + n < len(forest) and j + n < len(forest[i]):
            count += int(forest[i][j] and forest[i+n][j] and forest[i][j+n] and forest[i+n][j+n])
            n += 1
        return count

    total = 0
    for i in range(len(forest)):
        for j in range(len(forest[i])):
            if forest[i][j]:
                total += find_squares(forest, i, j)
                
    return total


def part2(forest):
    def find_squares(forest, i, j):
        count = 0

        # next vertex can be anywhere right or below from i, j
        jumps_to_check = [
            (x - i, y - j)
            for x in range(i, len(forest)) for y in range(j+1, len(forest[i]))
        ]

        for x, y in jumps_to_check:
            a = (i, j)
            b = (a[0] + x, a[1] + y)
            c = (b[0] + y, b[1] - x)
            d = (c[0] - x, c[1] - y)

            is_square = True
            for p in [b, c, d]:
                is_square &= (0 <= p[0] < len(forest)) and (0 <= p[1] < len(forest[p[0]]) and forest[p[0]][p[1]])

            count += int(is_square)

        return count

    total = 0
    for i in range(len(forest)):
        for j in range(len(forest[i])):
            if forest[i][j]:
                total += find_squares(forest, i, j)
                
    return total


forest = parse()
print(part1(forest))
print(part2(forest))

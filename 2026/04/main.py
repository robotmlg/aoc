import re
from itertools import product


def parse(name="input.txt"):
    with open(name) as f:
        return [l.strip() for l in f.readlines()]


def process(barcode):
    for n in range(1, len(barcode)):
        # take the first n characters as the candidate program
        prog = barcode[0:n]

        # compare the program to each barcode section
        i = n
        fail = False
        while i < len(barcode) and not fail:
            for j in range(n):
                if i + j >= len(barcode):
                    break
                i2 = i + j
                # if the program matches, continue
                if prog[j] == barcode[i2]:
                    continue
                # if the program has a character for a barcode question, that's great
                elif barcode[i2] == "?" and prog[j] != "?":
                    continue
                # if the program (from the first barcode section) has a question mark
                # and the barcode doesn't, fill the program
                elif prog[j] == "?" and barcode[i2] != "?":
                    prog = prog[:j] + barcode[i2] + prog[j+1:]
                # if the program character doesn't match the barcode, we're done
                else:
                    fail = True
                    break
            i += n
        if not fail:
            return n
    return len(barcode)


def part1(barcodes):
    return sum([process(b) for b in barcodes])


def part2(barcodes):
    return process("".join(barcodes))


def main():
    barcodes = parse()
    print(part1(barcodes))
    print(part2(barcodes))


if __name__ == "__main__":
    main()

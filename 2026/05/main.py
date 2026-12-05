class Button:
    string: str
    
    def __init__(self, string: str):
        # strip leading and trailing []
        self.string = string[1:len(string) - 1]

    def press(self, screen: int):
        if self.string == "bksp":
            if screen < 10:
                new_screen = 0
            else:
                new_screen = screen // 10
        elif self.string == "oct":
            new_screen = int(oct(screen)[2:])  # remove leading '0o'
        elif self.string.startswith("/"):
            operand = int(self.string[1:])
            new_screen = screen // operand
        elif self.string.startswith("*"):
            operand = int(self.string[1:])
            new_screen = screen * operand
        elif "->" in self.string:
            digits = self.string.split("->")
            new_screen = int(str(screen).replace(digits[0], digits[1]))
        else:
            new_screen = screen * 10 + int(self.string)

        if new_screen > 9999:
            return screen
        return new_screen

    def __repr__(self):
        return self.string


def parse(name="input.txt"):
    with open(name) as f:
        line = f.readline()
    strings = line.split()

    return [Button(s) for s in strings]


def process(buttons, max_presses=None):
    numbers = set([0])

    # fill the queue with first presses
    q = list([(b, 0, 1) for b in buttons])
    while q:
        button, screen, n = q.pop(0)
        if max_presses and n > max_presses:
            continue

        value = button.press(screen)
        
        if value in numbers:
            continue

        numbers.add(value)
        q.extend([(b, value, n + 1) for b in buttons])
        
    return numbers


def part1(buttons):
    numbers = process(buttons, 3)
    return sum(numbers)


def part2(buttons):
    numbers = process(buttons)
    return sum(numbers)
    

buttons = parse()
print(part1(buttons))
print(part2(buttons))


# commands in my input
# [oct] [bksp] [0->2] [*7] [9] [/2] [8] [1->9] [*5]
# example input
# [9] [*9] [/2] [1->9] [oct] [bksp]

from itertools import product


class append:
    def __init__(self, digit):
        self.digit = digit

    def operate(self, input):
        if input == "0":
            return str(self.digit)
        return input + str(self.digit)


class multiply:
    def __init__(self, digit):
        self.digit = digit

    def operate(self, input):
        return str(int(input) * self.digit)


class divide:
    def __init__(self, digit):
        self.digit = digit

    def operate(self, input):
        return str(int(int(input) / self.digit))


class replace:
    def __init__(self, fr, to):
        self.fr = str(fr)
        self.to = str(to)

    def operate(self, input):
        return input.replace(self.fr, self.to)


class octal:
    def __init__(self):
        pass

    def operate(self, input):
        return format(int(input), "o")


class backspace:
    def __init__(self):
        pass

    def operate(self, input):
        if len(input) == 1:
            return "0"
        return input[:-1]


class any_op:
    def __init__(self, name, d1, d2):
        self.name = name
        self.d1 = d1
        self.d2 = d2

    def __str__(self):
        return f"{self.name} ({self.d1} {self.d2})"

    def __repr__(self):
        return self.__str__()

    def to_op(self):
        if self.name == "a":
            return append(self.d1)
        if self.name == "m":
            return multiply(self.d1)
        if self.name == "d":
            return divide(self.d1)
        if self.name == "r":
            return replace(self.d1, self.d2)
        if self.name == "o":
            return octal()
        if self.name == "b":
            return backspace()


def do_operations(init, operations, part2=False):
    current = init
    for o in operations:
        new = o.operate(current)
        if not part2:
            current = new
        else:
            if len(new) <= 4:
                current = new
    return current


result = do_operations("8", [append(8), append(8), append(8)])
result = do_operations("1234", [backspace(), octal(), replace(1, 9), multiply(8)])


def get_buttons():
    return [
        any_op("a", 9, 0),
        any_op("m", 9, 0),
        any_op("d", 2, 0),
        any_op("r", 1, 9),
        any_op("o", 0, 0),
        any_op("b", 0, 0),
    ]


def do_part1(button_source):

    three_ops = product(button_source(), repeat=3)
    two_ops = product(button_source(), repeat=2)
    one_ops = product(button_source(), repeat=1)

    all_ops = [three_ops, two_ops, one_ops]

    results = set()
    results.add("0")  # press no buttons
    for some_ops in all_ops:
        c = 0
        for o in some_ops:
            ops = []
            raw_ops = []
            for an_o in o:
                ops.append(an_o.to_op())
                raw_ops.append(an_o)
            c = c + 1
            r = do_operations("0", ops)
            # print(r, raw_ops)
            results.add(r)
        # print(c)
    sum = 0
    for r in results:
        sum += int(r)
    return sum


print(do_part1(get_buttons))


# [oct] [bksp] [0->2] [*7] [9] [/2] [8] [1->9] [*5]
def get_buttons_puzzle():
    return [
        any_op("o", 0, 0),
        any_op("b", 0, 0),
        any_op("r", 0, 2),
        any_op("m", 7, 0),
        any_op("a", 9, 0),
        any_op("d", 2, 0),
        any_op("a", 8, 0),
        any_op("r", 1, 9),
        any_op("m", 5, 0),
    ]


print(do_part1(get_buttons_puzzle))


def do_part2(button_source):
    results = set()
    results.add("0")  # press no buttons
    for i in range(30):
        p_ops = product(button_source(), repeat=i)
        for o in p_ops:
            ops = []
            for an_o in o:
                ops.append(an_o.to_op())
            r = do_operations("0", ops, True)
            results.add(r)
        sum = 0
        for r in results:
            sum += int(r)
        print(i, sum)


do_part2(get_buttons)

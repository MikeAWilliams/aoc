# commands in my input
# [oct] [bksp] [0->2] [*7] [9] [/2] [8] [1->9] [*5]
# example input
# [9] [*9] [/2] [1->9] [oct] [bksp]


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


def do_operations(init, operations):
    current = init
    for o in operations:
        new = o.operate(current)
        current = new
    return current


result = do_operations("8", [append(8), append(8), append(8)])
result = do_operations("1234", [backspace(), octal(), replace(1, 9), multiply(8)])

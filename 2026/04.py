def get_data():
    with open("input4.txt", "r") as f:
        return f.read().splitlines()


def can_be_solved(barcode, solution_length):
    if solution_length == len(barcode):
        return True

    for i in range(solution_length):
        base = None
        for j in range(i, len(barcode), solution_length):
            if barcode[j] != "?":
                if base is None:
                    base = barcode[j]
                elif barcode[j] != base:
                    return False
    return True


def solve(barcode):
    for l in range(1, 9):
        if can_be_solved(barcode, l):
            return l


def solve_all(barcodes):
    total = 0
    for b in barcodes:
        s = solve(b)
        total += s
    return total


exaples = [
    "rgbrgbrgbr",
    "?rv",
    "o??v???y",
    "??bg?v??",
    "??b?????",
    "???",
]

data = get_data()
print(solve_all(exaples))
print(solve_all(data))

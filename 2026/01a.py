sample_data = [
    57,
    57,
    55,
    57,
    76,
    78,
    57,
    45,
    43,
    78,
    43,
    76,
    43,
    78,
    57,
    45,
    57,
    76,
    43,
    43,
    76,
]


def get_data():
    with open("input1a.txt", "r") as f:
        int_list = [int(line.strip()) for line in f]
        return int_list


def solve(data, most):
    counter = {}
    for n in data:
        if n in counter:
            counter[n] = counter[n] + 1
        else:
            counter[n] = 1
    keys = sorted(counter, key=counter.get, reverse=most)
    product = 1
    for i in range(3):
        product *= keys[i]
    return product


print(solve(sample_data, True))
data = get_data()
print(solve(data, True))
print(solve(sample_data, False))
print(solve(data, False))

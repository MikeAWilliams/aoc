def get_index(word, target):
    for i in range(len(word)):
        if word[i] == target:
            return i
    raise Exception(f"{target} not found in {word}")


def compute_dist(start, end):
    key = "roygbv"
    start_i = get_index(key, start)
    end_i = get_index(key, end)
    if end_i > start_i:
        return end_i - start_i
    return len(key) - start_i + end_i


def run_program(program):
    dist = 0
    p = "r"
    for l in program:
        dist += compute_dist(p, l)
        p = l
    return dist


def get_data():
    with open("input2.txt", "r") as f:
        return f.readline().strip()


print(run_program("obbvb"))
print(run_program("roygbv"))
print(run_program("vbgyor"))
print(run_program("vvvvvv"))
print(run_program(get_data()))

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


# print(run_program(get_data()))

quant_r = 0
quant_o = -1
quant_y = -1
quant_g = -1
quant_b = -1
quant_v = -1

for l in get_data():
    if l == "r":
        quant_r += 1
    elif l == "o":
        quant_o += 1
    elif l == "y":
        quant_y += 1
    elif l == "g":
        quant_g += 1
    elif l == "b":
        quant_b += 1
    elif l == "v":
        quant_v += 1


# Sigmund's idea
# best move is always to go to the same letter you are on which is 6
# So each r counts for 6, each v (accept for one) counts as 6 that one missing being when moving from r to v
# there are no ys in this example so when going from g to the next its not y 5, but b 4
total = 19 + quant_r * 6 + quant_o * 6 + quant_g * 6 + quant_b * 6 + quant_v * 6
print(get_data())
print(quant_b, quant_g, quant_o, quant_r, quant_v, quant_y)
print(total)


# better code to count letters

to_count = "roygbv"
counter_dict = {}
for l in to_count:
    counter_dict[l] = 0

for l in get_data():
    counter_dict[l] += 1
print(counter_dict)

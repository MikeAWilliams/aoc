def count_squares(map):
    w = len(map[0])
    h = len(map)
    count = 0
    for i in range(w):
        for j in range(h):
            if map[j][i] == "#":
                for i2 in range(i + 1, w):
                    if map[j][i2] == "#":
                        side = i2 - i
                        if j + side < h:
                            if map[j + side][i] == "#" and map[j + side][i2] == "#":
                                count += 1
    return count


def get_data():
    with open("input3.txt", "r") as f:
        return f.readlines()


has_5 = ["#.#.#", ".....", "#.#.#", ".....", "#.#.#"]
has_30 = [
    "#####",
    "#####",
    "#####",
    "#####",
    "#####",
]
print(count_squares(has_5))
print(count_squares(has_30))
data = get_data()
print(count_squares(data))

# pasrt 2
has_196 = [
    "#######",
    "#######",
    "#######",
    "#######",
    "#######",
    "#######",
    "#######",
]


def count_squares2(map):
    w = len(map[0])
    h = len(map)
    count = 0
    for i in range(w):
        for j in range(h):
            if map[j][i] == "#":
                for i2 in range(i + 1, w):
                    for j2 in range(j, h):
                        if map[j2][i2] == "#":
                            dx = i2 - i
                            dy = j2 - j
                            if (
                                i - dy >= 0
                                and j + dx < h
                                and i2 - dy < w
                                and j2 + dx < h
                            ):
                                if (
                                    map[j + dx][i - dy] == "#"
                                    and map[j2 + dx][i2 - dy] == "#"
                                ):
                                    count += 1
    return count


print(count_squares2(has_196))
print(count_squares2(data))

# I think the thing to do is compute the adjacency of every element in the graph
# Anything with less than 4 neighbors is on an edge. so delete it and update the adjacency count
# now you have a new edge, find and delete it by the same less than 4 neighbors rule
# evenutally you should have just one element with 4 neighbors and that is the middle

import math


def get_puzzle_input():
    with open("input6.txt", "r") as f:
        return f.read().splitlines()


class conectivity_list:
    def __init__(self, size):
        self.adj = [[] for _ in range(size + 1)]


def parse_input_line(line):
    index, rest = line.split("-")
    adjacency = rest.split(",")
    adjacency = [int(i) for i in adjacency]
    return int(index), adjacency


def get_max_element(input):
    result = 0
    for line in input:
        index, adj = parse_input_line(line)
        result = max(result, index)
        for i in adj:
            result = max(result, i)
    return result


def get_conectivity(lines):
    size = get_max_element(lines)
    result = conectivity_list(size)
    for l in lines:
        index, adj = parse_input_line(l)
        result.adj[index].extend(adj)
        for a in adj:
            result.adj[a].append(index)
    return result


def find_external_elements(conectivity):
    ext = []
    internal = []
    for i, adj in enumerate(conectivity.adj):
        l = len(adj)
        if l > 4:
            raise Exception(f"element {i} has to many neighbors {adj}")
        if l == 0:
            continue
        if l < 4:
            ext.append(i)
        else:
            internal.append(i)

    return ext, internal


def prune_conectivity(external, conectivity):
    for e in external:
        for i in conectivity.adj[e]:
            conectivity.adj[i].remove(e)
        conectivity.adj[e] = []


def get_square_side(conectivity):
    count = 0
    for i, adj in enumerate(conectivity.adj):
        if len(adj) > 0:
            count += 1
    return int(math.sqrt(count))


def print_grid(grid, width):
    side = len(grid)
    for j in range(side):
        row = ""
        for i in range(side):
            row += f"{grid[j][i]:{width}}"
        print(row)


def print_adjacency(conectivity):
    for i, a in enumerate(conectivity.adj):
        print(i, a)


def find_first_corner(conectivity):
    # find a corer, any corner. a corner has 2 neighbors
    for i, adj in enumerate(conectivity.adj):
        if len(adj) == 2:
            return i
    raise Exception("Didn't find a corner")


def get_zero_grid(side):
    return [[0 for _ in range(side)] for _ in range(side)]


def get_initial_grid(conectivity, side):
    grid = get_zero_grid(side)
    corner_index = find_first_corner(conectivity)
    # print("starting corner", corner_index)
    placed = set()
    # place the top row starting at 0,0. Then we will try to write general code for the other rows
    # hard code the corner
    i = 0
    grid[0][i] = corner_index
    placed.add(corner_index)
    # pick the first neighbor of the corner arbitrarily
    next = conectivity.adj[corner_index][0]
    i += 1
    while i < side:
        grid[0][i] = next
        placed.add(next)
        next_index = -1
        for a in conectivity.adj[next]:
            if a in placed:
                continue
            if len(conectivity.adj[a]) != 4:
                next_index = a
                break
        if next_index == -1:
            raise Exception(f"failed to find next index on {next}")
        next = next_index
        i += 1
    # a general row
    j = 1
    while j < side:
        for i in range(side):
            above = grid[j - 1][i]
            goes_here = -1
            for a in conectivity.adj[above]:
                if a in placed:
                    continue
                goes_here = a
                break
            if goes_here == -1:
                raise Exception(f"Unable to solve for row {j}, column {i}")
            grid[j][i] = goes_here
            placed.add(goes_here)
        j += 1
    return grid


def rotate_grid(grid):
    side = len(grid)
    new_grid = get_zero_grid(side)
    for i in range(side):
        for j in range(side):
            # y = -x but I need it to be positive adding side -1 fixes
            # x = y
            new_grid[side - 1 - i][j] = grid[j][i]
    return new_grid


def mirror_about_center_column(grid):
    size = len(grid)
    new_grid = get_zero_grid(size)
    for j in range(size):
        for i in range(size):
            new_grid[j][size - 1 - i] = grid[j][i]
    return new_grid


example_input = [
    "7-8",
    "6-9,8",
    "1-4,6",
    "5-7,6,2",
    "9-2,4",
    "3-1",
    "8-3",
]


def solve_part_1(lines):
    conectivity = get_conectivity(lines)
    external, internal = find_external_elements(conectivity)
    while len(internal) > 1:
        prune_conectivity(external, conectivity)
        external, internal = find_external_elements(conectivity)
    if len(internal) != 1:
        raise Exception(f"internal is to big {internal}")
    return internal[0]


def grid_matches_targets_with_translation(grid, targets):
    grid_coords = [None, None, None]
    side = len(grid)
    for j in range(side):
        for i in range(side):
            if grid[j][i] == 1 or grid[j][i] == 2 or grid[j][i] == 3:
                grid_coords[grid[j][i] - 1] = (i, j)
    if None in grid_coords:
        raise Exception("Unable to find 1, 2, or 3")

    accepted_delta = None
    for i in range(3):
        t = targets[i]
        g = grid_coords[i]
        delta = (t[0] - g[0], t[1] - g[1])
        if accepted_delta == None:
            accepted_delta = delta
        else:
            if accepted_delta[0] != delta[0] or accepted_delta[1] != delta[1]:
                return False, None
    if accepted_delta == None:
        raise Exception("Failed to find delta")
    return True, accepted_delta


print("ex1", solve_part_1(example_input))
print("pz1", solve_part_1(get_puzzle_input()))

known_coordinates_ex = [
    (11, 20),
    (10, 22),
    (12, 20),
]

target_ex = 7

known_coordinates_pz = [
    (47, 30),
    (29, 59),
    (56, 35),
]

target_pz = 2026


def solve_part_2(lines, knowns, target_id):
    conectivity = get_conectivity(lines)
    side = get_square_side(conectivity)
    grid = get_initial_grid(conectivity, side)

    # now we need to check if we have solved it
    # if we have get coordinates of the target_id
    # if not rotate 90 and check again
    # do this 3 times (4 total rotations, 0, 90, 180, 270
    # if still no solution flip allong the middle column
    # now repeate the above

    found_it = False
    flips = 0
    while not found_it:
        for rotations in range(3):
            found, delta = grid_matches_targets_with_translation(grid, knowns)
            if found:
                found_it = True
                break
            grid = rotate_grid(grid)
            # print("after rotate")
            # print_grid(grid, 5)
            found, delta = grid_matches_targets_with_translation(grid, knowns)
            if found:
                found_it = True
        if not found_it:
            grid = mirror_about_center_column(grid)
            # print("after mirror")
            # print_grid(grid, 5)
            flips += 1
            if flips == 2:
                raise Exception("Failed to find solution. To many flips")
    # print("This may be it")
    # find the target and return the tuple of its coordinates
    for j in range(side):
        for i in range(side):
            if grid[j][i] == target_id:
                return (i + delta[0], j + delta[1])
    raise Exception("Failed to find target")


print("ex2", solve_part_2(example_input, known_coordinates_ex, target_ex))
print("pz2", solve_part_2(get_puzzle_input(), known_coordinates_pz, target_pz))

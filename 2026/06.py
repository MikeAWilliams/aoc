# I think the thing to do is compute the adjacency of every element in the graph
# Anything with less than 4 neighbors is on an edge. so delete it and update the adjacency count
# now you have a new edge, find and delete it by the same less than 4 neighbors rule
# evenutally you should have just one element with 4 neighbors and that is the middle


import enum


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


print("ex", solve_part_1(example_input))
print("pz", solve_part_1(get_puzzle_input()))

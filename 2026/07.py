from statistics import multimode


class At:
    def __init__(self, name, cord):
        self.name = name
        self.coord = cord

    def get_dependents(self):
        return []

    def set_coord(self, node_map):
        pass

    def can_get(self):
        return True

    def get_coord(self):
        return self.coord


class From:
    def __init__(self, name, offset, start):
        self.name = name
        self.offset = offset
        self.start = start
        self.coord = None

    def get_dependents(self):
        return [self.start]

    def set_coord(self, node_map):
        if not self.start in node_map:
            raise Exception(f"{self.name} unable to find {self.start}")
        start_obj = node_map[self.start]
        if not start_obj.can_get():
            raise Exception(
                f"{self.name} cannot set coord because {self.start} is still unknown"
            )
        start_coord = start_obj.get_coord()
        self.coord = (start_coord[0] + self.offset[0], start_coord[1] + self.offset[1])

    def can_get(self):
        return self.coord != None

    def get_coord(self):
        if not self.coord:
            raise Exception(f"{self.name} coord is still unknown")
        return self.coord


class Between:
    def __init__(self, name, node1, node2):
        self.name = name
        self.node1 = node1
        self.node2 = node2
        self.coord = None

    def get_dependents(self):
        return [self.node1, self.node2]

    def set_coord(self, node_map):
        if not self.node1 in node_map:
            raise Exception(f"{self.name} unable to find {self.node1}")
        if not self.node2 in node_map:
            raise Exception(f"{self.name} unable to find {self.node2}")

        node1_obj = node_map[self.node1]
        if not node1_obj.can_get():
            raise Exception(
                f"{self.name} cannot set coord because {self.node1} is still unknown"
            )
        node2_obj = node_map[self.node2]
        if not node2_obj.can_get():
            raise Exception(
                f"{self.name} cannot set coord because {self.node2} is still unknown"
            )

        node1_coord = node1_obj.get_coord()
        node2_coord = node2_obj.get_coord()

        self.coord = (
            (node1_coord[0] + node2_coord[0]) / 2,
            (node1_coord[1] + node2_coord[1]) / 2,
        )

    def can_get(self):
        return self.coord != None

    def get_coord(self):
        if not self.coord:
            raise Exception(f"{self.name} coord is still unknown")
        return self.coord


def run_test_operations():
    my_map = {}

    a = At("silly", (1, 2))
    my_map[a.name] = a

    f = From("to and from", (-1, -1), "silly")
    my_map[f.name] = f
    print(f.get_dependents())
    print(f.can_get())
    print(f.set_coord(my_map))
    print(f.can_get())
    print(f.get_coord())

    print("\ndoing b\n")

    b = Between("between", "to and from", "silly")
    print(b.get_dependents())
    print(b.can_get())
    print(b.set_coord(my_map))
    print(b.can_get())
    print(b.get_coord())


example_input = [
    "A is at 10606,13707",
    "B is +17,-161 from A",
    "C is -91,+60 from D",
    "E is at 10379,13888",
    "G is +0,-0 from H",
    "SHOVEL is between F and C",
    "F is at 9960,13817",
    "D is between E and B",
]


def get_map(string_list):
    result = {}
    for s in string_list:
        elements = s.split(" ")
        name = elements[0]
        e2 = elements[2]
        if e2 == "at":
            coord_str = elements[3]
            coord_list = coord_str.split(",")
            a = At(name, (int(coord_list[0]), int(coord_list[1])))
            result[name] = a
        elif e2 == "between":
            if elements[4] != "and":
                raise Exception("They are messing with us")
            b = Between(name, elements[3], elements[5])
            result[name] = b
        else:
            if elements[3] != "from":
                raise Exception("They are fing with us")
            coord_str = e2
            coord_list = coord_str.split(",")
            f = From(name, (int(coord_list[0]), int(coord_list[1])), elements[4])
            result[name] = f
    return result


def find_by_dfs_recursive(node_map, to_find):
    if not to_find in node_map:
        raise Exception(f"{to_find} not in node_map")
    target_node = node_map[to_find]
    if target_node.can_get():
        return
    dep = target_node.get_dependents()
    for d in dep:
        find_by_dfs_recursive(node_map, d)
    target_node.set_coord(node_map)


def get_puzzle_input():
    with open("input7.txt", "r") as f:
        return f.read().splitlines()


example_map = get_map(example_input)
find_by_dfs_recursive(example_map, "SHOVEL")
print("wow I got here")
s = example_map["SHOVEL"]
print(s.can_get())
print(s.get_coord())

print("\n starting puzzle1\n")
puzzle_lines = get_puzzle_input()
puzzle_map = get_map(puzzle_lines)
find_by_dfs_recursive(puzzle_map, "SHOVEL")
print("wow I got here")
s = puzzle_map["SHOVEL"]
print(s.can_get())
print(s.get_coord())


def get_nodes_defined_more_than_once(lines):
    seen = {}
    multiples = {}
    for l in lines:
        elements = l.split(" ")
        if elements[0] in seen:
            if elements[0] in multiples:
                multiples[elements[0]].append(l)
            else:
                ans = []
                ans.append(seen[elements[0]])
                ans.append(l)
                multiples[elements[0]] = ans
        seen[elements[0]] = l
    return multiples


print("\n starting puzzle 2\n")

multiples = get_nodes_defined_more_than_once(puzzle_lines)
max_len = 0
has_hmvf = []
for name, lines in multiples.items():
    max_len = max(max_len, len(lines))
    print(name, lines)
    for l in lines:
        if "HMVF" in l:
            has_hmvf = lines
print(max_len)
print(has_hmvf)

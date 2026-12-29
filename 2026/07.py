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

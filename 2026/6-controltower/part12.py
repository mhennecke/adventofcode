import os
import networkx as nx

script_dir = os.path.dirname(os.path.realpath(__file__))
input_file = os.path.join(script_dir, 'input')
test_input_file = os.path.join(script_dir, 'test.input')


def read_data(file_name: str) -> nx.Graph:
    with open(file_name, 'r') as f:
        lines = map(lambda s: s.replace('-', ' ').replace(',', ' '), f.readlines())
        return nx.parse_adjlist(lines, nodetype=int)


def center_node(G: nx.Graph) -> int:
    nx.draw_networkx(G, labels={n: n for n in G.nodes()}, with_labels=True, pos=nx.spring_layout(G))
    return nx.center(G)[0]


def coordinate(G: nx.Graph, node: int, pos: dict[int, tuple[int, int]]) -> tuple[int, int]:
    candidates = dict()
    for anchor, s in pos.items():
        candidates[anchor] = set()
        d = nx.shortest_path_length(G, source=anchor, target=node)
        center = complex(*s)
        for x in range(0, d + 1):
            y = d - x
            for sx in (-1, 1):
                for sy in (-1, 1):
                    candidates[anchor].add(center + complex(sx * x, sy * y))
    intersection = set.intersection(*candidates.values())

    if len(intersection) > 1:
        x1, y1 = pos[1]
        for corner in [n for n, d in G.degree() if d == 2]:
            distances = nx.single_source_shortest_path_length(G, corner)
            d_anchor = distances[1]

            directions = [
                (sx, sy)
                for sx in (-1, 1)
                for sy in (-1, 1)
                if all(
                    sx * (x - x1) + sy * (y - y1) == distances[anchor] - d_anchor
                    for anchor, (x, y) in pos.items()
                )
            ]
            if len(directions) != 1:
                raise ValueError(f"Cannot determine orientation of corner {corner}")
            sx, sy = directions[0]
            target_offset = distances[node] - d_anchor
            intersection = {
                z for z in intersection
                if sx * (z.real - x1) + sy * (z.imag - y1) == target_offset
            }

    if not intersection:
        raise ValueError("No intersection found")
    if len(intersection) > 1:
        raise ValueError("Multiple intersections found")
    z = intersection.pop()
    return (int(z.real), int(z.imag))


# part 1
assert center_node(read_data(test_input_file)) == 6
print(center_node(read_data(input_file)))

# part 2
assert coordinate(read_data(test_input_file), 7, {1: (11, 20), 2: (10, 22), 3: (12, 20)}) == (12, 22)
print(coordinate(read_data(input_file), 2026, {1: (47, 30), 2: (29, 59), 3: (56, 35)}))

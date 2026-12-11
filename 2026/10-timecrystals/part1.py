import math
import os

import networkx as nx

script_dir = os.path.dirname(os.path.realpath(__file__))
input_file = os.path.join(script_dir, 'input')
test_input_file = os.path.join(script_dir, 'test.input')

Maze = list[str]


def read_data(file_name: str) -> list[Maze]:
    mazes = []
    with open(file_name, 'r') as f:
        maze = []
        for line in f.read().splitlines():
            if line == '':
                mazes.append(maze)
                maze = []
            else:
                maze.append(line)
        if maze:
            mazes.append(maze)
    return mazes


def start(maze: Maze) -> tuple[int, int]:
    for j, line in enumerate(maze):
        for i, s in enumerate(line):
            if s == 'S':
                return (j, i)


def maze_to_graph(m: Maze) -> nx.Graph:
    g = nx.Graph()
    for j, line in enumerate(m):
        for i, s in enumerate(line):
            if s != '#':
                g.add_node((j, i), type=s)
                for dj, di in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                    nj, ni = j + dj, i + di
                    if 0 <= nj < len(m) and 0 <= ni < len(line) and m[nj][ni] != '#':
                        g.add_edge((j, i), (nj, ni))
    return g


def maze_instructions(mazes: list[Maze]) -> int:
    graphs = [maze_to_graph(maze) for maze in mazes]

    instructions = []
    for graph in graphs:
        graph_instructions = 0
        start_nodes = [n for n in graph.nodes() if graph.nodes[n].get("type", "") == "@"]
        target_nodes = [n for n in graph.nodes() if graph.nodes[n].get("type", "") == "S"]

        for start_node in start_nodes:
            for target_node in target_nodes:
                try:
                    path = nx.shortest_path(graph, source=start_node, target=target_node)
                    graph_instructions += len(path) - 1
                    target_nodes.remove(target_node)
                    break
                except nx.NetworkXNoPath:
                    continue
        instructions.append(graph_instructions)
    return math.prod(instructions)


assert maze_instructions(read_data(test_input_file)) == 48384
print(maze_instructions(read_data(input_file)))

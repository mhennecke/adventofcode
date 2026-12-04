from itertools import combinations
import os

script_dir = os.path.dirname(os.path.realpath(__file__))
input_file = os.path.join(script_dir, 'input')
test_input_files = [os.path.join(script_dir, f'test2.input{i}') for i in range(8)]


def read_data(file_name: str) -> list[str]:
    with open(file_name, 'r') as f:
        return f.read().splitlines()


def nr_rotated_squares(data: list[str]) -> int:
    squares = 0
    z_trees = []
    for y, line in enumerate(data):
        for x, c in enumerate(line):
            if c == '#':
                z_trees.append(x + y * 1j)

    candidate_pairs = list(combinations(z_trees, 2))
    visited = set()
    for candidate_pair in candidate_pairs:
        z1, z2 = candidate_pair
        d = z2 - z1
        z1_d = z1 + d * 1j
        z2_d = z2 + d * 1j

        def is_inside(z):
            return 0 <= z.imag < len(data) and 0 <= z.real < len(data[0])

        if is_inside(z1_d) and is_inside(z2_d):
            if frozenset([z1, z2, z1_d, z2_d]) not in visited and data[int(z1_d.imag)][int(z1_d.real)] == '#' and data[int(z2_d.imag)][int(z2_d.real)] == '#':
                visited.add(frozenset([z1, z2, z1_d, z2_d]))
                squares += 1

    return squares


assert nr_rotated_squares(read_data(test_input_files[0])) == 1
assert nr_rotated_squares(read_data(test_input_files[1])) == 1
assert nr_rotated_squares(read_data(test_input_files[2])) == 1
assert nr_rotated_squares(read_data(test_input_files[3])) == 1
assert nr_rotated_squares(read_data(test_input_files[4])) == 6
assert nr_rotated_squares(read_data(test_input_files[5])) == 6
assert nr_rotated_squares(read_data(test_input_files[6])) == 5
assert nr_rotated_squares(read_data(test_input_files[7])) == 196

data = read_data(input_file)
print(nr_rotated_squares(data))

from itertools import combinations
import os

script_dir = os.path.dirname(os.path.realpath(__file__))
input_file = os.path.join(script_dir, 'input')
test_input_files = [os.path.join(script_dir, f'test.input{i}') for i in range(10)]


def read_data(file_name: str) -> list[str]:
    with open(file_name, 'r') as f:
        return f.read().splitlines()


def nr_squares(data: list[str]) -> int:
    squares = 0
    for y, line in enumerate(data):
        i_trees = [i for i, c in enumerate(line) if c == '#']
        candidate_pairs = combinations(i_trees, 2)
        for candidate_pair in candidate_pairs:
            (x1, x2) = candidate_pair
            d = x2 - x1
            if y + d < len(data):
                if data[y + d][x1] == '#' and data[y + d][x2] == '#':
                    squares += 1
    return squares


assert nr_squares(read_data(test_input_files[0])) == 1
assert nr_squares(read_data(test_input_files[1])) == 1
assert nr_squares(read_data(test_input_files[2])) == 1
assert nr_squares(read_data(test_input_files[3])) == 1
assert nr_squares(read_data(test_input_files[4])) == 2
assert nr_squares(read_data(test_input_files[5])) == 2
assert nr_squares(read_data(test_input_files[6])) == 2
assert nr_squares(read_data(test_input_files[7])) == 2
assert nr_squares(read_data(test_input_files[8])) == 5
assert nr_squares(read_data(test_input_files[9])) == 30


data = read_data(input_file)
print(nr_squares(data))

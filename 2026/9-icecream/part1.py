import os
import numpy as np

script_dir = os.path.dirname(os.path.realpath(__file__))
input_file = os.path.join(script_dir, 'input')
test_input_files = [os.path.join(script_dir, f'test.input{i}') for i in range(3)]


def read_data(file_name: str) -> np.ndarray:
    with open(file_name, 'r') as f:
        return np.array([list(line) for line in f.read().splitlines()], dtype='S1')


def get_cell(data: np.ndarray, row_idx: int, col_idx: int) -> bytes:
    if 0 <= row_idx < data.shape[0] and 0 <= col_idx < data.shape[1]:
        return data[row_idx, col_idx]
    return b'#'


def get_neighbor_cell(data: np.ndarray, row_idx: int, col_idx: int, direction: str) -> bytes:
    d = {'up': [0, -1], 'down': [0, 1], 'left': [-1, 0], 'right': [1, 0]}
    neighbor_row_idx = row_idx + d[direction][1]
    neighbor_col_idx = col_idx + d[direction][0]
    return get_cell(data, neighbor_row_idx, neighbor_col_idx)


def print_data(data: np.ndarray) -> None:
    for row in data:
        print(''.join(cell.decode() for cell in row))


def deduce_traces(data: np.ndarray, full: bool = False) -> tuple[np.ndarray, bool]:
    d = {'up': [0, -1], 'down': [0, 1], 'left': [-1, 0], 'right': [1, 0]}
    dir_to_valid_neighbor_types = {
        'up': set([b'|', b'7', b'F']),
        'left': set([b'-', b'F', b'L']),
        'down': set([b'|', b'L', b'J']),
        'right': set([b'-', b'7', b'J'])
    }
    dir_to_valid_types = {
        'up': set([b'|', b'L', b'J']),
        'left': set([b'-', b'7', b'J']),
        'down': set([b'|', b'F', b'7']),
        'right': set([b'-', b'L', b'F'])
    }

    set_to_process = set()
    for row_idx, row in enumerate(data):
        for col_idx, cell in enumerate(row):
            if cell == b'.':
                set_to_process.add((row_idx, col_idx))
    changes = True
    while changes:
        changes = False
        for cell_pos in set_to_process.copy():
            row_idx, col_idx = cell_pos
            cell = data[row_idx, col_idx]

            valid_dirs = set()
            potential_dirs = set()
            for dir in d:
                neighbor_cell = get_neighbor_cell(data, row_idx, col_idx, dir)
                if neighbor_cell == b'.':
                    potential_dirs.add(dir)
                if neighbor_cell in dir_to_valid_neighbor_types[dir]:
                    valid_dirs.add(dir)

            trace_dirs = valid_dirs if len(valid_dirs) == 2 else valid_dirs | potential_dirs
            if len(trace_dirs) == 2:
                first_dir, second_dir = trace_dirs
                potential_cell_types = dir_to_valid_types[first_dir] & dir_to_valid_types[second_dir]
                if len(potential_cell_types) == 1:
                    data[row_idx, col_idx] = potential_cell_types.pop()
                    set_to_process.remove((row_idx, col_idx))
                    changes = True
                else:
                    raise ValueError("Ambiguous cell type for position ({}, {})".format(row_idx, col_idx))

    if full:
        raise NotImplementedError("Full deduction of traces not implemented")

    return (data, len(set_to_process) == 0)


def print_time(data: np.ndarray) -> int:
    type_time = {
        b'|': 2,
        b'-': 3,
        b'F': 5,
        b'7': 7,
        b'L': 11,
        b'J': 13
    }
    total_time = 0
    for row_idx, row in enumerate(data):
        for col_idx, cell in enumerate(row):
            total_time += type_time.get(cell, 0) * (1 + row_idx + 1000 * col_idx)
    return total_time


assert print_time(deduce_traces(read_data(test_input_files[0]))[0]) == 50104
assert print_time(deduce_traces(read_data(test_input_files[1]))[0]) == 1853455
assert print_time(deduce_traces(read_data(test_input_files[2]))[0]) == 290521
print(print_time(deduce_traces(read_data(input_file))[0]))

# assert print_time(deduce_traces(read_data(test_input_files[1]), full=True)[0]) == 2663193
# assert print_time(deduce_traces(read_data(test_input_files[2]), full=True)[0]) == 662985
# print(print_time(deduce_traces(read_data(input_file), full=True)[0]))

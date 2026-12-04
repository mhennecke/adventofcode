from collections import defaultdict
import math
import os

script_dir = os.path.dirname(os.path.realpath(__file__))
input_file = os.path.join(script_dir, 'input')
test_input_files = [os.path.join(script_dir, f'test.input{i}') for i in range(1)]


def read_data(file_name: str) -> list[int]:
    with open(file_name, 'r') as f:
        return list(map(int, f.readlines()))


def most_common(data: list[int], reverse: bool = True, top_n: int = 3) -> int:
    counts = defaultdict(int)
    for i in range(len(data)):
        counts[data[i]] += 1

    most_common_values = sorted(counts, key=lambda x: counts[x], reverse=reverse)[:top_n]
    return math.prod(most_common_values)


assert most_common(read_data(test_input_files[0])) == 186276
assert most_common(read_data(test_input_files[0]), reverse=False) == 193050

data = read_data(input_file)
print(most_common(data))
print(most_common(data, reverse=False))

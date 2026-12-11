import os

import parse
from dataclasses import dataclass

script_dir = os.path.dirname(os.path.realpath(__file__))
input_file = os.path.join(script_dir, 'input')
test_input_file = os.path.join(script_dir, 'test.input')


@dataclass
class PasswordConfig:
    seed: str
    start: int
    length: int


def read_data(file_name: str) -> PasswordConfig:
    with open(file_name, 'r') as f:
        result = parse.parse('Seed: {:w}\nPassword start: {:d}\nPassword length: {:d}', f.read())
        if result:
            seed, start, length = result
            return PasswordConfig(seed, start, length)


def derive_password(config: PasswordConfig) -> str:
    n = 0
    password = config.seed
    while len(password) < config.start + config.length:
        password += password[n:2*n+1][::-1]  # assume no out-of-bounds read
        n += 1
    return password[config.start-1:config.start + config.length - 1]


def block_range(n: int, seed: str) -> tuple[int, int]:
    end = len(seed) + n * (n + 1) // 2
    return end - n + 1, end


def find_block_containing_index(index: int, seed: str) -> int:
    low, high = 1, 1
    while block_range(high, seed)[1] < index:
        low, high = high + 1, high * 2

    while low < high:
        mid = (low + high) // 2
        if index <= block_range(mid, seed)[1]:
            high = mid
        else:
            low = mid + 1
    return low


def backtrack_to_password(target_index: int, seed: str) -> int:
    while target_index > len(seed):
        block = find_block_containing_index(target_index, seed)
        start, _ = block_range(block, seed)
        # The first character of block n comes from position 2*n - 1.
        target_index = 2 * block - 1 - (target_index - start)
    return target_index


def derive_password_part2(config: PasswordConfig) -> str:
    start = config.start + 10 ** 14
    return ''.join(
        config.seed[backtrack_to_password(index, config.seed) - 1]
        for index in range(start, start + config.length)
    )


test_config = read_data(test_input_file)
config = read_data(input_file)

assert derive_password(test_config) == 'dceacbed'
print(derive_password(config))

assert derive_password_part2(test_config) == 'edebcaac'
print(derive_password_part2(config))

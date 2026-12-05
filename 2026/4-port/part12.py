import os
from itertools import islice

script_dir = os.path.dirname(os.path.realpath(__file__))
input_file = os.path.join(script_dir, 'input')
test_input_file = os.path.join(script_dir, 'test.input')
test2_input_file = os.path.join(script_dir, 'test2.input')


def read_data(file_name: str) -> list[str]:
    with open(file_name, 'r') as f:
        return f.read().splitlines()


def shortest_sequence(barcode: str) -> str:
    for seq_length in range(1, len(barcode) + 1):
        for i in range(seq_length):
            c = None
            is_valid = True
            for c_j in islice(barcode, i, len(barcode), seq_length):
                if c_j == '?' or c_j == c:
                    continue
                if c is None:
                    c = c_j
                else:
                    is_valid = False
                    break
            if not is_valid:
                break
        if is_valid:
            return seq_length
    raise ValueError("No valid sequence found")


def nr_instructions(barcodes: str) -> int:
    instructions = 0

    for i, barcode in enumerate(barcodes):
        seq_length = shortest_sequence(barcode)
        instructions += seq_length

    return instructions

 
assert nr_instructions(read_data(test_input_file)) == 16
print(nr_instructions(read_data(input_file)))

assert nr_instructions([''.join(read_data(test2_input_file))]) == 16
print(nr_instructions([''.join(read_data(input_file))]))

import os
from typing import Union

import parse
from sympy import Expr, Symbol, linsolve

script_dir = os.path.dirname(os.path.realpath(__file__))
input_file = os.path.join(script_dir, 'input')
test_input_file = os.path.join(script_dir, 'test.input')


def read_data(file_name: str) -> list[str]:
    with open(file_name, 'r') as f:
        return [line.strip() for line in f.readlines()]


def find_node(instructions: list[Union[str, tuple[int, int]]], coordinates: dict[str, tuple[int, int]], target: str) -> tuple[int, int]:
    target_instructions = [i for i in instructions if isinstance(i, str) and i.startswith(f"{target} is ")]
    for instruction in target_instructions:
        if target in coordinates:
            return coordinates[target]
        if ' at ' in instruction:
            _, x, y = parse.parse('{:w} is at {:d},{:d}', instruction)
            coordinates[target] = (x, y)
            return (x, y)
        if ' between ' in instruction:
            _, node1, node2 = parse.parse('{:w} is between {:w} and {:w}', instruction)
            x1, y1 = find_node(instructions, coordinates, node1)
            x2, y2 = find_node(instructions, coordinates, node2)
            x = (x1 + x2) // 2
            y = (y1 + y2) // 2
            coordinates[target] = (x, y)
            return (x, y)
        if ' from ' in instruction:
            _, dx, dy, ref_node = parse.parse('{:w} is {:d},{:d} from {:w}', instruction)
            rx, ry = find_node(instructions, coordinates, ref_node)
            x, y = rx + dx, ry + dy
            coordinates[target] = (x, y)
            return (x, y)
        raise ValueError(f"Unknown instruction format: {instruction}")


def to_expression(full_instruction: str, symbols: dict[str, Symbol]) -> list[Expr]:
    source_node, instruction = parse.parse('{:w} is {}', full_instruction)
    xs, ys = symbols.setdefault(f"{source_node}_x", Symbol(f"{source_node}_x")), symbols.setdefault(f"{source_node}_y", Symbol(f"{source_node}_y"))
    if instruction.startswith('at '):
        x, y = parse.parse('at {:d},{:d}', instruction)
        return [xs - x, ys - y]
    if instruction.startswith('between '):
        node1, node2 = parse.parse('between {:w} and {:w}', instruction)
        x1, y1 = symbols.setdefault(f"{node1}_x", Symbol(f"{node1}_x")), symbols.setdefault(f"{node1}_y", Symbol(f"{node1}_y"))
        x2, y2 = symbols.setdefault(f"{node2}_x", Symbol(f"{node2}_x")), symbols.setdefault(f"{node2}_y", Symbol(f"{node2}_y"))
        return [2 * xs - (x1 + x2), 2 * ys - (y1 + y2)]
    if instruction.startswith('+') or instruction.startswith('-'):
        dx, dy, ref_node = parse.parse('{:d},{:d} from {:w}', instruction)
        rx, ry = symbols.setdefault(f"{ref_node}_x", Symbol(f"{ref_node}_x")), symbols.setdefault(f"{ref_node}_y", Symbol(f"{ref_node}_y"))
        return [rx + dx - xs, ry + dy - ys]
    raise ValueError(f"Unknown instruction format: {instruction}")


def solve_for_target(instructions: list[str], target: str) -> list[int]:
    # linear system of equations
    f: list[Expr] = []
    symbols: dict[str, Symbol] = {}
    for instruction in instructions:
        f.extend(to_expression(instruction, symbols))

    x, y = symbols[f"{target}_x"], symbols[f"{target}_y"]
    order = [x, y, *(s for s in symbols.values() if s not in (x, y))]
    (solution,) = linsolve(f, order)
    return solution[:2]


assert find_node(read_data(test_input_file), {}, "SHOVEL") == (10185, 13797)
print(find_node(read_data(input_file), {}, "SHOVEL"))


instructions = read_data(input_file)
print(solve_for_target(instructions, "X"))

import operator
import os
from pathlib import Path

from lark import Lark, Token, Tree

script_dir = os.path.dirname(os.path.realpath(__file__))
input_file = os.path.join(script_dir, 'input')
test_input_file = os.path.join(script_dir, 'test.input')

grammar = r"""
    start: instruction (_NEWLINE instruction)* _NEWLINE?

    instruction: "acc" "=" update condition?

    ?update: operand "+" operand -> add
            |operand "-" operand -> sub

    ?operand: "acc"      -> accumulator
            | SIGNED_INT -> number

    condition: "if" "acc" COMPARISON SIGNED_INT

    COMPARISON: "<" | ">"
    _NEWLINE: /\n/

    %import common.SIGNED_INT
    %import common.WS_INLINE
    %ignore WS_INLINE
"""


def read_data(file_name: str | Path) -> Tree[Token]:
    parser = Lark(grammar, parser='lalr')
    return parser.parse(Path(file_name).read_text(encoding='utf-8'))


def get_operands(update: Tree, acc: int) -> tuple[int, int]:
    left, right = update.children
    left_val = acc if left.data == 'accumulator' else int(left.children[0])
    right_val = acc if right.data == 'accumulator' else int(right.children[0])
    return left_val, right_val


def run_acc(instructions: Tree, init: int = 2026) -> int:
    acc = init
    for instr in instructions.children:
        if instr.data == 'instruction':
            update = instr.children[0]
            condition = instr.children[1] if len(instr.children) > 1 else None
            left_val, right_val = get_operands(update, acc)
            op = operator.add if update.data == 'add' else operator.sub
            if condition:
                comp, val = condition.children
                val = int(val)
                if comp == '<' and not (acc < val):
                    continue
                if comp == '>' and not (acc > val):
                    continue
            acc = op(left_val, right_val)
    return acc


def update_interval(instruction: Tree, interval: tuple[int, int]) -> list[tuple[int, int]]:
    lo, hi = interval
    update = instruction.children[0]
    condition = instruction.children[1] if len(instruction.children) > 1 else None
    left_val, right_val = get_operands(update, 0)

    if update.data == 'add':
        offset = left_val + right_val
        pre_lo, pre_hi = lo - offset, hi - offset
    elif update.children[0].data == 'accumulator':
        pre_lo, pre_hi = lo + right_val, hi + right_val
    else:
        pre_lo, pre_hi = left_val - hi, left_val - lo
    if not condition:
        return [(pre_lo, pre_hi)]

    comp, token = condition.children
    val = int(token)
    if comp == '<':
        run = (pre_lo, min(pre_hi, val - 1))
        skip = (max(lo, val), hi)
    else:
        run = (max(pre_lo, val + 1), pre_hi)
        skip = (lo, min(hi, val))
    return [(start, end) for start, end in (run, skip) if start <= end]


def merge_intervals(intervals: list[tuple[int, int]]) -> list[tuple[int, int]]:
    if not intervals:
        return []
    intervals.sort()
    merged = [intervals[0]]
    for lo, hi in intervals[1:]:
        last_lo, last_hi = merged[-1]
        if lo <= last_hi + 1:
            merged[-1] = (last_lo, max(last_hi, hi))
        else:
            merged.append((lo, hi))
    return merged


def run_acc_backwards(instructions: Tree, init: int = 2026) -> int:
    intervals = [(init, init)]
    for instr in reversed(instructions.children):
        predecessors = [update_interval(instr, interval) for interval in intervals]
        intervals = merge_intervals([i for sublist in predecessors for i in sublist])
    return sum(hi - lo + 1 for lo, hi in intervals)


assert run_acc(read_data(test_input_file)) == 3545
print(run_acc(read_data(input_file)))

assert run_acc_backwards(read_data(test_input_file)) == 40
print(run_acc_backwards(read_data(input_file)))

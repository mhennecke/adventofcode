import os
import math
from collections import deque

script_dir = os.path.dirname(os.path.realpath(__file__))
input_file = os.path.join(script_dir, 'input')
test_input_file = os.path.join(script_dir, 'test.input')


def read_data(file_name: str) -> list[str]:
    with open(file_name, 'r') as f:
        return f.readline().split()


def press_button(node: int, button: str) -> int:
    if button == "[bksp]":
        return int(str(node)[:-1]) if node > 9 else 0
    if button == "[oct]":
        return int(oct(node)[2:])
    if '*' in button:
        d = int(button[2:-1])
        return node * d
    if '/' in button:
        d = int(button[2:-1])
        return node // d
    if '->' in button:
        d1 = int(button[1])
        d2 = int(button[4])
        return int(str(node).replace(str(d1), str(d2)))

    return node * 10 + int(button[1:-1])


def reachable_sum_distinct(buttons: list[str], presses: int = 3, limit: int = 10 ** 4) -> int:
    seen: set[int] = {0}
    queue: deque[tuple[int, tuple[list[str], int]]] = deque([(0, ([], 0))])

    while queue:
        (node, (path, depth)) = queue.popleft()
        if depth >= presses:
            continue

        for button in buttons:
            new_node = press_button(node, button)
            if new_node >= limit:
                continue
            if new_node not in seen:
                seen.add(new_node)
                queue.append((new_node, (path + [button], depth + 1)))
                # print(f"queue.append {new_node:>5} level {depth + 1} via {' '.join(path + [button])}")
    return sum(seen)


assert press_button(0, "[3]") == 3
assert press_button(3, "[3]") == 33
assert press_button(0, "[*11]") == 0
assert press_button(123, "[*11]") == 1353
assert press_button(118, "[/7]") == 16
assert press_button(16, "[/7]") == 2
assert press_button(101, "[1->8]") == 808
assert press_button(0, "[0->8]") == 8
assert press_button(123, "[oct]") == 173
assert press_button(173, "[oct]") == 255
assert press_button(26, "[bksp]") == 2
assert press_button(2, "[bksp]") == 0
assert press_button(0, "[0->9]") == 9
assert press_button(0, "[/3]") == 0
assert press_button(press_button(press_button(0, "[9]"), "[9]"), "[9]") == 999
assert reachable_sum_distinct(read_data(test_input_file)) == 4268
assert reachable_sum_distinct(read_data(test_input_file), presses=math.inf) == 35332647

print(reachable_sum_distinct(read_data(input_file)))
print(reachable_sum_distinct(read_data(input_file), presses=math.inf))

from collections import defaultdict
import os

script_dir = os.path.dirname(os.path.realpath(__file__))
input_file = os.path.join(script_dir, 'input')
test_input_files = [os.path.join(script_dir, f'test.input{i}') for i in range(1)]


def read_data(file_name: str) -> str:
    with open(file_name, 'r') as f:
        return f.readline()


def travel_distance(program: str, waypoints: str = 'roygbv') -> int:
    current_waypoint = 0
    distance = 0
    pc = 0
    while pc < len(program):
        instruction = program[pc]
        next_waypoint = waypoints.index(instruction)
        d_a = next_waypoint - current_waypoint
        distance += len(waypoints) if d_a == 0 else d_a % len(waypoints)
        current_waypoint = next_waypoint
        pc += 1
    return distance


def furthest_travel_distance(program: str, waypoints: str = 'roygbv') -> int:
    histogram = defaultdict(int)
    for c in program:
        histogram[c] += 1
    sorted_program = ''
    for i in range(len(waypoints)):
        max_waypoint = waypoints[-i]
        sorted_program += max_waypoint * histogram[max_waypoint]

    return travel_distance(sorted_program)


assert travel_distance('obbvb') == 16
assert travel_distance('roygbv') == 11
assert travel_distance('vbgyor') == 30
assert travel_distance('vvvvvv') == 35

assert furthest_travel_distance('rybryb') == 32
assert furthest_travel_distance('vrvbvg') == 33
assert furthest_travel_distance('groovyyoyo') == 55
assert furthest_travel_distance('roygbvroygbvroygbv') == 103

data = read_data(input_file)
print(travel_distance(data))
print(furthest_travel_distance(data))

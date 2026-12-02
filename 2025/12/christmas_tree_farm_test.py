# Christmas Tree Farm - https://adventofcode.com/2025/day/12
from math import prod

from aoclib import ints


def q1(filename: str) -> int:
    with open(filename) as f:
        elements = f.read().strip().split("\n\n")

    areas = []
    for element in elements[:-1]:
        areas.append(sum(line.count("#") for line in element.splitlines()[1:]))

    total = 0
    for line in elements[-1].splitlines():
        dimensions_str, requirements_str = line.split(": ")
        available_area = prod(ints(dimensions_str))
        required_area = sum(count * areas[shape_id] for shape_id, count in enumerate(ints(requirements_str)))

        if available_area > required_area:
            total += 1

    return total


def test_q1():
    assert q1("test.txt") == 3
    assert q1("data.txt") == 406

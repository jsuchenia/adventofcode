# Dusty Shed - https://adventofcode.com/2026/day/1
from collections import Counter
from math import prod


def get_data(filename: str) -> list[str]:
    with open(filename) as f:
        lines = f.read().strip().splitlines()
    return lines


def q1(filename: str) -> int:
    data = get_data(filename)
    counter = Counter(data)
    numbers = [int(n[0]) for n in counter.most_common(3)]
    return prod(numbers)


def q2(filename: str) -> int:
    data = get_data(filename)
    counter = Counter(data)
    counter = Counter(data)
    least_common = counter.most_common()[:-4:-1]
    numbers = [int(n[0]) for n in least_common]
    return prod(numbers)


def test_q1():
    assert q1("test.txt") == 186276
    assert q1("data.txt") == 208811148


def test_q2():
    assert q2("test.txt") == 193050
    assert q2("data.txt") == 120000000

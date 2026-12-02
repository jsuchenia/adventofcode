# Dusty Shed - https://adventofcode.com/2026/day/1
from collections import Counter
from math import prod


def get_data(filename: str) -> list[str]:
    with open(filename) as f:
        lines = f.read().strip().splitlines()
    return lines


def q1(filename: str) -> int:
    return prod([int(n[0]) for n in Counter(get_data(filename)).most_common(3)])


def q2(filename: str) -> int:
    return prod([int(n[0]) for n in Counter(get_data(filename)).most_common()[:-4:-1]])


def test_q1():
    assert q1("test.txt") == 186276
    assert q1("data.txt") == 208811148


def test_q2():
    assert q2("test.txt") == 193050
    assert q2("data.txt") == 36672000

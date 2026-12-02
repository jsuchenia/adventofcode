# Fulminating Farmland - https://adventofcode.com/2026/day/2
from collections import Counter

PATTERN = "roygbv"
LOC = {c: pos for pos, c in enumerate(PATTERN)}


def get_from_file(filename: str) -> str:
    with open(filename, "r") as f:
        return f.read().strip()


def q1(program: str) -> int:
    cur = 0
    result = 0
    for c in program:
        next_loc = LOC[c]
        diff = next_loc - cur
        if diff <= 0:
            diff += len(PATTERN)
        cur = next_loc
        result += diff
    return result


def q2(program: str) -> int:
    cur_pos = 0
    result = 0
    counts = {c: l for c, l in Counter(program).items()}
    # When all elements are on the list - that's the magic solutino
    # return 6 * len(program) - len(counts)

    while counts:
        for new_pos in range(cur_pos, cur_pos - len(PATTERN), -1):
            abs_pos = new_pos % len(PATTERN)
            next_c = PATTERN[abs_pos]
            diff = (abs_pos - cur_pos) % len(PATTERN)
            if diff == 0:
                diff += len(PATTERN)

            if next_c in counts:
                counts[next_c] -= 1
                cur_pos = abs_pos
                result += diff

                if counts[next_c] == 0:
                    del counts[next_c]
                break
    return result


def test_q1():
    assert q1("obbvb") == 16
    assert q1("roygbv") == 11
    assert q1("vbgyor") == 30
    assert q1("vvvvvv") == 35
    assert q1(get_from_file("data.txt")) == 3895


def test_q2():
    assert q2("rybryb") == 32
    assert q2("vrvbvg") == 33
    assert q2("groovyyoyo") == 55
    assert q2("roygbvroygbvroygbv") == 103
    assert q2(get_from_file("data.txt")) == 6337

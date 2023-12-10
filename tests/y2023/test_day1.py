"""2023 - Day 1"""
from py_aoc.y2023 import day1

EXAMPLE_DATA = """1abc2
pqr3stu8vwx
a1b2c3d4e5f
treb7uchet
"""


def test_parser() -> None:
    """Test parsing"""
    expected = [
        "1abc2",
        "pqr3stu8vwx",
        "a1b2c3d4e5f",
        "treb7uchet",
    ]
    assert expected == day1.parse_list(EXAMPLE_DATA)


def test_find_numbers() -> None:
    """Testing Day 1 - Part 1 - Finding numbers"""
    expected = [12, 38, 15, 77]
    assert expected == day1.find_numbers(day1.parse_list(EXAMPLE_DATA))


def test_part1() -> None:
    """Testing Day 1 - Part 1 Example"""
    data = day1.parse_list(EXAMPLE_DATA)
    assert 142 == day1.part1(data)


#def test_part2() -> None:
#    """Testing Day 2 - Part 2 Example"""
#    data = day1.parse_to_list_of_list_of_ints(EXAMPLE_DATA)
#    assert 45000 == day1.part2(data)

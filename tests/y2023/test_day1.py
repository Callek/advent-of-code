"""2023 - Day 1"""
import pytest

from py_aoc.y2023 import day1

EXAMPLE_DATA = """1abc2
pqr3stu8vwx
a1b2c3d4e5f
treb7uchet
"""

EXAMPLE_DATA_2 = """two1nine
eightwothree
abcone2threexyz
xtwone3four
4nineeightseven2
zoneight234
7pqrstsixteen
"""


@pytest.mark.parametrize(
    ("data", "expected"),
    (
        (EXAMPLE_DATA, ["1abc2", "pqr3stu8vwx", "a1b2c3d4e5f", "treb7uchet"]),
        (
            EXAMPLE_DATA_2,
            [
                "two1nine",
                "eightwothree",
                "abcone2threexyz",
                "xtwone3four",
                "4nineeightseven2",
                "zoneight234",
                "7pqrstsixteen",
            ],
        ),
    ),
)
def test_parser(data: str, expected: list[str]) -> None:
    """Test parsing"""
    assert expected == day1.parse_list(data)


@pytest.mark.parametrize(
    ("data", "expected", "extended"),
    (
        (EXAMPLE_DATA, [12, 38, 15, 77], False),
        (EXAMPLE_DATA_2, [29, 83, 13, 24, 42, 14, 76], True),
    ),
)
def test_find_numbers(data: str, expected: list[int], extended: bool) -> None:
    """Testing Day 1 - Part 1 - Finding numbers"""
    assert expected == day1.find_numbers(day1.parse_list(data), use_extended=extended)


def test_part1() -> None:
    """Testing Day 1 - Part 1 Example"""
    data = day1.parse_list(EXAMPLE_DATA)
    assert 142 == day1.part1(data)


def test_part2() -> None:
    """Testing Day 1 - Part 2 Example"""
    data = day1.parse_list(EXAMPLE_DATA_2)
    assert 281 == day1.part2(data)

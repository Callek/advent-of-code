"""2023 - Day 1"""
import os
import re
from pathlib import Path

inputfile = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "../../../2023/days/1/input.txt")
)

ENGLISH_TO_NUM = {
    "one": "1",
    "two": "2",
    "three": "3",
    "four": "4",
    "five": "5",
    "six": "6",
    "seven": "7",
    "eight": "8",
    "nine": "9",
}


def parse_list(data: str) -> list[str]:
    """Parsing Logic"""
    return data.strip().split("\n")


def find_digit_in_row(row: str, digit: re.Pattern) -> str:
    """Find the first number in a string

    digit re.Pattern (compiled regex for matching the digit)
    """

    matched = digit.search(row)
    assert matched
    val = matched.group(0)
    if val.isdigit():
        return val
    if val in ENGLISH_TO_NUM:
        return ENGLISH_TO_NUM[val]
    return ENGLISH_TO_NUM[val[::-1]]


def find_numbers(data: list[str], use_extended=False) -> list[int]:
    """Finds the set of numbers for the given row

    use_extended (bool): Whether to also use the english word rather than just digits

    Returns list of ints, where each int is the given
        rows first digit combined with its second digit
    """
    nums: list[int] = []
    first_digit_re: re.Pattern[str]
    second_digit_re: re.Pattern[str]

    if use_extended:
        first_digit_re = re.compile(rf'\d|{"|".join(ENGLISH_TO_NUM.keys())}')
        second_digit_re = re.compile(
            # reverse the english strings
            rf'\d|{"|".join([k[::-1] for k in ENGLISH_TO_NUM])}'
        )
    else:
        first_digit_re = re.compile(r"\d")
        second_digit_re = first_digit_re
    for row in data:
        first_dig = find_digit_in_row(row, first_digit_re)
        # Get second digit by looking in the reversed row
        second_dig = find_digit_in_row(row[::-1], second_digit_re)
        final_num = int(f"{first_dig}{second_dig}")
        assert 100 > final_num > 9
        nums.append(final_num)
    return nums


def part1(data: list[str]) -> int:
    """Part 1

    Sum all digits
    """
    return sum(find_numbers(data))


def part2(data: list[str]) -> int:
    """Part 2

    Sum all digits
    """
    return sum(find_numbers(data, use_extended=True))


def main() -> None:
    """Main Logic"""

    raw_data = Path(inputfile).read_text()
    data = parse_list(raw_data)
    print(f"{__doc__} - Part 1: {part1(data)}")
    print(f"{__doc__} - Part 2: {part2(data)}")

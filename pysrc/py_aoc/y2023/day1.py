"""2023 - Day 1"""
import os
import re
from pathlib import Path

inputfile = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "../../../2023/days/1/input.txt")
)


def parse_list(data: str) -> list[str]:
    """Parsing Logic"""
    return data.strip().split("\n")


def find_numbers(data: list[str]) -> list[int]:
    """Finds the set of numbers for the given row

    Returns list of ints, where each int is the given
        rows first digit combined with its second digit
    """
    nums: list[int] = []
    digit = re.compile(r'\d')
    for row in data:
        first_match = digit.search(row)
        assert first_match
        first_dig = first_match.group(0)
        # Get second digit by looking in the reversed row
        second_match = digit.search(row[::-1])
        assert second_match
        second_dig = second_match.group(0)
        final_num = int(f"{first_dig}{second_dig}")
        assert final_num > 9 and final_num < 100
        nums.append(final_num)
    return nums



def part1(data: list[str]) -> int:
    """Part 1

    Sum all digits
    """
    return sum(find_numbers(data))


#def part2(data: list[list[int]]) -> int:
#    """Part 2
#
#    Sort the sums of all elf food and return the sum of the top 3
#    """
#    sorted_calories = sorted(sum(elf) for elf in data)
#    return sum(sorted_calories[-3:])


def main() -> None:
    """Main Logic"""

    raw_data = Path(inputfile).read_text()
    data = parse_list(raw_data)
    print(f"{__doc__} - Part 1: {part1(data)}")
    #print(f"{__doc__} - Part 2: {part2(data)}")

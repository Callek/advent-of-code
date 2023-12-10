"""2023 - Day 2"""
import os
import re
from dataclasses import dataclass
from pathlib import Path

inputfile = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "../../../2023/days/2/input.txt")
)


@dataclass
class CubeSet:
    """Represents a given set of green, red, and blue cubes"""

    green: int = 0
    red: int = 0
    blue: int = 0

    def __le__(self, other: object) -> bool:
        if not isinstance(other, CubeSet):
            return False
        return (
            self.green <= other.green
            and self.red <= other.red
            and self.blue <= other.blue
        )


@dataclass
class GameData:
    """Represents a given game, with multiple pulls of cubes."""

    number: int
    sets: list[CubeSet]


def parse_list(data: str) -> list[str]:
    """Parsing Logic"""
    return data.strip().split("\n")


def parse_games(data: list[str]) -> list[GameData]:
    """Give a list of games"""
    game_re = re.compile(r"^Game (?P<number>\d+)$")
    set_re = re.compile(
        r"(?:(?:(?P<green>\d+) green)|(?:(?P<red>\d+) red)|(?:(?P<blue>\d+) blue)|, )*"
    )
    all_games: list[GameData] = []
    for line in data:
        raw_game, raw_sets = line.split(": ")
        game_number_match = game_re.match(raw_game)
        assert game_number_match

        game_number = int(game_number_match["number"])
        cubesets = []
        for cubeset_raw in raw_sets.split("; "):
            set_matched = set_re.match(cubeset_raw)
            assert set_matched
            cubesets.append(
                CubeSet(
                    **{
                        k: int(v)
                        for k, v in set_matched.groupdict().items()
                        if v is not None
                    }
                )
            )
        all_games.append(GameData(number=game_number, sets=cubesets))
    return all_games


def part1(games: list[GameData]) -> int:
    """Part 1

    Find which games are valid
    """
    maxset = CubeSet(red=12, green=13, blue=14)
    games_ok: filter[GameData] = filter(
        lambda g: all(cubeset <= maxset for cubeset in g.sets), games
    )
    return sum(g_ok.number for g_ok in games_ok)


# def part2(data: list[str]) -> int:
#     """Part 2
#
#     Sum all digits
#     """
#     return sum(find_numbers(data, use_extended=True))


def main() -> None:
    """Main Logic"""

    raw_data = Path(inputfile).read_text()
    data = parse_list(raw_data)
    games = parse_games(data)
    print(f"{__doc__} - Part 1: {part1(games)}")
    # print(f"{__doc__} - Part 2: {part2(data)}")

"""2023 - Day 2"""

from py_aoc.y2023 import day2

EXAMPLE_DATA = """Game 1: 3 blue, 4 red; 1 red, 2 green, 6 blue; 2 green
Game 2: 1 blue, 2 green; 3 green, 4 blue, 1 red; 1 green, 1 blue
Game 3: 8 green, 6 blue, 20 red; 5 blue, 4 red, 13 green; 5 green, 1 red
Game 4: 1 green, 3 red, 6 blue; 3 green, 6 red; 3 green, 15 blue, 14 red
Game 5: 6 red, 1 blue, 3 green; 2 blue, 1 red, 2 green
"""


def test_parser() -> None:
    """Test Day2"""
    raw_lines = day2.parse_list(EXAMPLE_DATA)
    expected = [
        day2.GameData(
            # Game 1: 3 blue, 4 red; 1 red, 2 green, 6 blue; 2 green
            number=1,
            sets=[
                day2.CubeSet(blue=3, red=4),
                day2.CubeSet(red=1, green=2, blue=6),
                day2.CubeSet(green=2),
            ],
        ),
        day2.GameData(
            # Game 2: 1 blue, 2 green; 3 green, 4 blue, 1 red; 1 green, 1 blue
            number=2,
            sets=[
                day2.CubeSet(blue=1, green=2),
                day2.CubeSet(green=3, blue=4, red=1),
                day2.CubeSet(green=1, blue=1),
            ],
        ),
        day2.GameData(
            # Game 3: 8 green, 6 blue, 20 red; 5 blue, 4 red, 13 green; 5 green, 1 red
            number=3,
            sets=[
                day2.CubeSet(green=8, blue=6, red=20),
                day2.CubeSet(blue=5, red=4, green=13),
                day2.CubeSet(green=5, red=1),
            ],
        ),
        day2.GameData(
            # Game 4: 1 green, 3 red, 6 blue; 3 green, 6 red; 3 green, 15 blue, 14 red
            number=4,
            sets=[
                day2.CubeSet(green=1, red=3, blue=6),
                day2.CubeSet(green=3, red=6),
                day2.CubeSet(green=3, blue=15, red=14),
            ],
        ),
        day2.GameData(
            # Game 5: 6 red, 1 blue, 3 green; 2 blue, 1 red, 2 green
            number=5,
            sets=[
                day2.CubeSet(red=6, blue=1, green=3),
                day2.CubeSet(blue=2, red=1, green=2),
            ],
        ),
    ]
    assert expected == day2.parse_games(raw_lines)


def test_part1() -> None:
    """Testing Day 2 - Part 1 Example"""
    data = day2.parse_list(EXAMPLE_DATA)
    games = day2.parse_games(data)
    assert 8 == day2.part1(games)


def test_part2() -> None:
    """Testing part 2"""
    data = day2.parse_list(EXAMPLE_DATA)
    games = day2.parse_games(data)
    min_cubsets = [g.min_cubset() for g in games]
    expected_min_cubesets = [
        day2.CubeSet(red=4, green=2, blue=6),
        day2.CubeSet(red=1, green=3, blue=4),
        day2.CubeSet(red=20, green=13, blue=6),
        day2.CubeSet(red=14, green=3, blue=15),
        day2.CubeSet(red=6, green=3, blue=2),
    ]
    assert min_cubsets == expected_min_cubesets
    expected_power_cubsets = [48, 12, 1560, 630, 36]
    assert expected_power_cubsets == [cs.power() for cs in expected_min_cubesets]

    # Test part 2 fully
    assert 2286 == day2.part2(games)


# def test_part2() -> None:
#     """Testing Day 1 - Part 2 Example"""
#     data = day1.parse_list(EXAMPLE_DATA_2)
#     assert 281 == day1.part2(data)

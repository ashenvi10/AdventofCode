from pathlib import Path
import pytest

from advent_of_code.day3 import TreeSquareFinder

@pytest.mark.parametrize(
        "filename, expected",
        [
            ("day3a.txt", 1),
            ("day3b.txt", 2),
            ("day3c.txt", 5),
            ("day3d.txt", 30),
        ]
)
def test_part1(data_dir: Path, filename: str, expected: int):

    assert TreeSquareFinder(Path(data_dir / filename)).count_all_squares() == expected
   
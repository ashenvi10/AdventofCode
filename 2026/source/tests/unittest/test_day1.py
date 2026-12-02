from pathlib import Path

from advent_of_code.day1 import RecordSorter
from advent_of_code.utils import text_to_lines


def test_part1(data_dir: Path):

    input_data = text_to_lines(data_dir / "day1.txt")
    record_sorter = RecordSorter(input_data)

    assert record_sorter.get_part1_product() == 186276

def test_part2(data_dir: Path):

    input_data = text_to_lines(data_dir / "day1.txt")
    record_sorter = RecordSorter(input_data)

    assert record_sorter.get_part2_product() == 193050

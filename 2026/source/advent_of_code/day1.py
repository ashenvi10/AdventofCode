from pathlib import Path
from collections import defaultdict, OrderedDict

from advent_of_code.utils import text_to_lines

class RecordSorter:

    input: list[str]
    input_dict: dict[str, int]

    def __init__(self, input_data: list[str]):
        self.input = input_data
        self.sorted_input_dict = self.convert_input_to_sorted_dict()
    
    def convert_input_to_sorted_dict(self) -> dict[str, int]:
        """Sorts list into a dict with element as key and number of occurrences as value"""

        data_dict = defaultdict(int)

        for element in self.input:
            data_dict[element] += 1

        return OrderedDict(sorted(data_dict.items(), key=lambda item: item[1]))

    def get_int_key(self, index: int):
        """The key by index and return as int"""
        try:
            return int(list(self.sorted_input_dict.keys())[index])
        except Exception as e:
            print(e)

    def get_part1_product(self):
        return self.get_int_key(-1) * self.get_int_key(-2) * self.get_int_key(-3)

    def get_part2_product(self):
        return self.get_int_key(0) * self.get_int_key(1) * self.get_int_key(2)


if __name__ == "__main__":
    input_data = text_to_lines(Path("2026/inputs/day1.txt"))
    record_sorter = RecordSorter(input_data)
    print(record_sorter.get_part1_product())
    print(record_sorter.get_part2_product())


from pathlib import Path
from collections import defaultdict
from functools import cached_property

from advent_of_code.utils import read_file

# red (r), orange (o), yellow (y), green (g), blue (b), violet (v)
COLOUR_PATTERN = "roygbv"

class FarmhandRobot:

    def __init__(self, colour_pattern: str = COLOUR_PATTERN):

        self.colour_pattern = colour_pattern

    @cached_property
    def _repeated_colour_pattern(self) -> str:
        """Repeat the pattern twice for ease of finding next element distance"""

        return self.colour_pattern + self.colour_pattern

    def get_next_move_distance(self, *, current_colour: str, next_colour: str) -> int:

        current_colour_idx = self._repeated_colour_pattern.index(current_colour)
        next_colour_idx = self._repeated_colour_pattern[current_colour_idx+1:].index(next_colour)

        return next_colour_idx + 1

    def compute_distance_travelled(self, *, input: str, starting_colour: str = "r") -> int:

        if starting_colour not in self.colour_pattern:
            raise ValueError(f"Starting colour {starting_colour} not in colour pattern {self.colour_pattern}.")
        
        total_distance_travelled = 0

        new_input = starting_colour + input

        for current_colour, next_colour in zip(new_input[:-1], new_input[1:], strict=True):
            total_distance_travelled += self.get_next_move_distance(
                current_colour=current_colour, next_colour=next_colour
            )
        return total_distance_travelled

    def compute_max_distance_travelled(self, *, input: str, starting_colour: str = "r") -> int:

        if starting_colour not in self.colour_pattern:
            raise ValueError(f"Starting colour {starting_colour} not in colour pattern {self.colour_pattern}.")

        rearranged_input = self._rearrange_input(input=input, starting_colour=starting_colour)

        return self.compute_distance_travelled(input=rearranged_input, starting_colour=starting_colour)

    def _rearrange_input(self,  *, input: str, starting_colour: str) -> str:

        input_dict = defaultdict(int)
        for element in input:
            input_dict[element] += 1

        rearranged_input: str = ""

        start_idx = self.colour_pattern.index(starting_colour)
        longest_distance_order = starting_colour + self.colour_pattern[:start_idx][::-1] + self.colour_pattern[start_idx+1:][::-1]

        for colour in longest_distance_order:
            rearranged_input += colour * input_dict[colour]

        return rearranged_input


if __name__ == "__main__":
    input_data = read_file(Path("2026/inputs/day2.txt"))
    farmhand_robot = FarmhandRobot()
    print(farmhand_robot.compute_distance_travelled(input=input_data))
    print(farmhand_robot.compute_max_distance_travelled(input=input_data))
    
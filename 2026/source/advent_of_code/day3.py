from pathlib import Path
import dataclasses
import numpy as np

@dataclasses.dataclass(frozen=True)
class TreeCoordinates:
    x: int
    y: int

    def is_in_row(self, row: int) -> bool:
        return self.x == row

class TreeSquareFinder:

    tree_matrix: np.ndarray
    tree_coordinates: list[TreeCoordinates]
    
    def __init__(self, filepath: Path):

        self.tree_matrix = np.genfromtxt(filepath, dtype=str, comments=None, delimiter=1)
        self.tree_coordinates = self._get_tree_coordinates(self.tree_matrix)

    def _get_tree_coordinates(self, tree_matrix: np.ndarray) -> list[TreeCoordinates]:
        coordinates = np.argwhere(tree_matrix == "#")
        return [TreeCoordinates(x=coord[0], y=coord[1]) for coord in coordinates]

    def count_all_squares(self) -> int:

        num_squares = 0

        num_rows = self.tree_matrix.shape[0]
        for row in range(num_rows):

            trees_in_row = [tree for tree in self.tree_coordinates if tree.is_in_row(row)]

            for idx, tree_start in enumerate(trees_in_row):

                for tree_next in trees_in_row[idx+1:]:

                    dist_from_start = tree_next.y - tree_start.y

                    trees_to_make_square = (
                        TreeCoordinates(x=tree_start.x + dist_from_start, y=tree_start.y),
                        TreeCoordinates(x=tree_next.x + dist_from_start, y=tree_next.y)
                    )

                    if all([(tree in self.tree_coordinates) for tree in trees_to_make_square]):
                        num_squares += 1


        return num_squares




if __name__ == "__main__":
    tree_square_finder = TreeSquareFinder(Path("2026/inputs/day3.txt"))
    print(tree_square_finder.count_all_squares())



                    
            



    
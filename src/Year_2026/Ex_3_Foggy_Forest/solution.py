def get_input_data(path: str) -> list[list[str]]:
    with open(path, encoding="utf-8") as file:
        return [list(line.strip()) for line in file if line.strip()]

    raise Exception("error")


def solution_part_1(grid: list[list[str]]) -> int:
    res = 0

    for r, row in enumerate(grid):
        for c, col in enumerate(row):
            if grid[r][c] == "#":
                res += count_square_exists(grid, r, c)
    return res


def count_square_exists(grid: list[list[str]], r_start: int, c_start: int) -> int:
    res = 0
    rows = len(grid)
    cols = len(grid[r_start])
    for c in range(c_start + 1, cols):
        # if we find an # then we need to check an equal distance below from the starting posisiton and also form where we found the #
        if grid[r_start][c] == "#":
            side_len = c - c_start
            r_bottom = r_start + side_len
            if r_bottom < rows:
                if grid[r_bottom][c_start] == "#" and grid[r_bottom][c] == "#":
                    res += 1
    return res


def solution_part_2(sequence: str) -> int:
    # to get the longest path we want to go to all r's, then to all v's then to all b's and so on
    index, sequence = move_color_to_front("r", sequence, 0)
    index, sequence = move_color_to_front("v", sequence, index)
    index, sequence = move_color_to_front("b", sequence, index)
    index, sequence = move_color_to_front("g", sequence, index)
    index, sequence = move_color_to_front("y", sequence, index)
    index, sequence = move_color_to_front("o", sequence, index)

    return solution_part_1(sequence)


def move_color_to_front(toMove: str, sequence: str, startIndex: int) -> tuple[int, str]:
    index = startIndex
    sequenceList = list(sequence)
    for step, color in enumerate(sequenceList):
        if color == toMove:
            temp = sequenceList[index]
            sequenceList[index] = sequenceList[step]
            sequenceList[step] = temp
            index += 1

    return (index, "".join(sequenceList))

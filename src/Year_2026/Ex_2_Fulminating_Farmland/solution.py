def get_input_data(path: str) -> str:
    with open(path, encoding="utf-8") as file:
        for line in file:
            return line
    raise Exception("error")


def get_distance(fromColor, toColor, repeating):
    initial = 0
    while repeating[initial] != fromColor:
        initial += 1
    last = 1
    while True:
        if repeating[(initial + last) % len(repeating)] == toColor:
            return last
        last += 1
    raise Exception("shouldnt reach here")


def solution_part_1(sequence: str) -> int:
    repeating = "roygbv"

    fullDistance = 0
    lastColor = "r"
    for color in sequence:
        distance = get_distance(lastColor, color, repeating)
        fullDistance += distance
        lastColor = color

    return fullDistance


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

def get_input_data(path: str)->list[str]:
    with open(path, encoding="utf-8") as file:
        return [line.strip() for line in file if line.strip()]


def solution_part_1(barcodes: list[str]) -> int:
    res=0
    # the sequence is at min 0, to a max of the len(barcode)
    # start with the min of each letter. if that doesnt work then try 2 of each letters and so on until max
    colors=['r','o','y','g','b','v']
    instructions:list[str]=list()
    for i in range(0,9):
        populate_instructions(colors,i,"",instructions)
    instructions.remove('')

    for barcode in barcodes:
        for instruction in instructions:
            # we have all instructions, ascending. check if we use each instruction ascending until one works
            if fits(instruction,barcode):
                res+=len(instruction)
                break

    return res

def fits(instruction:str , barcode:str)->bool:
    # put an instruction from the beginning. then multiple until length >= len(barcode)
    # after that perform a check if all the initial letters in the barcode ar at the same position in the newly generated instruction
    # if yes then it fits, otherwise not
    new_instruction=instruction
    while len(new_instruction)<len(barcode):
        new_instruction+=instruction

    for i,letter in enumerate(barcode):
        if letter!='?' and new_instruction[i]!=barcode[i]:
            return False

    return True


def populate_instructions(colors:list[str], length:int,curr:str,combinations:list[str]):
    if(len(curr)==length):
        combinations.append(curr)
        return

    start=len(curr)
    indices= [(start + i) % len(colors) for i in range(len(colors))]

    for i in indices:
        populate_instructions(colors,length,curr+colors[i],combinations)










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

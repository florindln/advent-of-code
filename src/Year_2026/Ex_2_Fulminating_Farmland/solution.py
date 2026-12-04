def getInputData(path: str) -> str:
    with open(path, encoding="utf-8") as file:
        for line in file:
            return line
    raise Exception("error")


def getDistance(fromColor, toColor, repeating):
    initial = 0
    while repeating[initial] != fromColor:
        initial += 1
    last = 1
    while True:
        if repeating[(initial + last) % len(repeating)] == toColor:
            return last
        last += 1
    raise Exception("shouldnt reach here")


def solutionPart1(sequence: str) -> int:
    repeating = "roygbv"

    fullDistance = 0
    lastColor = "r"
    for color in sequence:
        distance = getDistance(lastColor, color, repeating)
        fullDistance += distance
        lastColor = color

    return fullDistance

def solutionPart2(sequence: str) -> int:
    #to get the longest path we want to go to all r's, then to all v's then to all b's and so on
    (index,sequence)=moveColorToFront('r',sequence,0)
    (index,sequence)=moveColorToFront('v',sequence,index)
    (index,sequence)=moveColorToFront('b',sequence,index)
    (index,sequence)=moveColorToFront('g',sequence,index)
    (index,sequence)=moveColorToFront('y',sequence,index)
    (index,sequence)=moveColorToFront('o',sequence,index)

    return solutionPart1(sequence)    


def moveColorToFront(toMove:str,sequence:str,startIndex:int) -> tuple[int, str]:
    index=startIndex
    sequenceList=list(sequence)
    for step,color in enumerate(sequenceList):
        if color==toMove:
            temp=sequenceList[index]
            sequenceList[index]=sequenceList[step]
            sequenceList[step]=temp
            index+=1

    return (index,"".join(sequenceList))

if __name__ == "__main__":
    dataTest = getInputData("src/Year_2026/Ex_2_Fulminating_Farmland/inputTest.txt")
    assert dataTest == "obbvb", "Expected obbvb"

    solutionPart1_TestData = solutionPart1(dataTest)
    assert solutionPart1_TestData == 16, f"Expected 16,got {solutionPart1_TestData}"

    dataReal=getInputData("src/Year_2026/Ex_2_Fulminating_Farmland/input.txt")
    solutionPart1_RealData= solutionPart1(dataReal)
    assert solutionPart1_RealData == 3697, f"Expected 3697,got {solutionPart1_RealData}"

    solutionPart2_TestData = solutionPart2('rybryb')
    assert solutionPart2_TestData == 32, f"Expected 32,got {solutionPart2_TestData}"

    solutionPart2_TestData2 = solutionPart2('roygbvroygbvroygbv')
    assert solutionPart2_TestData2 == 103, f"Expected 103,got {solutionPart2_TestData2}"

    solutionPart2_RealData= solutionPart2(dataReal)
    assert solutionPart2_RealData == 6109, f"Expected 6109,got {solutionPart2_RealData}"

    print("All tests passed.")

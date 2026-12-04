package Year_2026.Ex_1_Dusty_Shed;


import org.junit.jupiter.api.Test;

import java.io.FileNotFoundException;
import java.util.List;

import static org.junit.jupiter.api.Assertions.assertEquals;


class SolutionTest {
    @Test
    void getInputData() throws FileNotFoundException {
        var dataTest= Solution.getInputData("src/Year_2026/Ex_1_Dusty_Shed/inputTest.txt");
        assertEquals(57,dataTest.get(0));
    }

    @Test
    void solutionPart1_TestData() throws FileNotFoundException {
        var dataTest= Solution.getInputData("src/Year_2026/Ex_1_Dusty_Shed/inputTest.txt");
        var solution= Solution.solutionPart1(dataTest);
        assertEquals(186276,solution);
    }

    @Test
    void solutionPart1_RealData() throws FileNotFoundException {
        var dataTest = Solution.getInputData("src/Year_2026/Ex_1_Dusty_Shed/input.txt");
        var solution = Solution.solutionPart1(dataTest);
        assertEquals(206750750, solution);
    }

    @Test
    void solutionPart2_TestData() throws FileNotFoundException {
        var dataTest= Solution.getInputData("src/Year_2026/Ex_1_Dusty_Shed/inputTest.txt");
        var solution= Solution.solutionPart2(dataTest);
        assertEquals(193050,solution);
    }

    @Test
    void solutionPart2_RealData() throws FileNotFoundException {
        var dataTest= Solution.getInputData("src/Year_2026/Ex_1_Dusty_Shed/input.txt");
        var solution= Solution.solutionPart2(dataTest);
        assertEquals(25145320,solution);
    }

}
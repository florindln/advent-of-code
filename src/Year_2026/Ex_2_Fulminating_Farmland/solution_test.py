import unittest
import solution

class TestSolution(unittest.TestCase):
    def test_data_test(self):
        dataTest = solution.get_input_data("src/Year_2026/Ex_2_Fulminating_Farmland/inputTest.txt")
        self.assertEqual(dataTest, "obbvb")

    def test_solution_part1_test_data(self):
        dataTest = solution.get_input_data("src/Year_2026/Ex_2_Fulminating_Farmland/inputTest.txt")
        solutionPart1_TestData = solution.solution_part_1(dataTest)
        self.assertEqual(
            solutionPart1_TestData,
            16,
        )

    def test_solution_part1_real_data(self):
        dataReal = solution.get_input_data("src/Year_2026/Ex_2_Fulminating_Farmland/input.txt")
        solutionPart1_RealData = solution.solution_part_1(dataReal)
        self.assertEqual(
            solutionPart1_RealData,
            3697,
        )

    def test_solution_part2_test_data(self):
        solutionPart2_TestData = solution.solution_part_2("rybryb")
        self.assertEqual(
            solutionPart2_TestData,
            32,
        )

    def test_solution_part2_test_data2(self):
        solutionPart2_TestData2 = solution.solution_part_2("roygbvroygbvroygbv")
        self.assertEqual(
            solutionPart2_TestData2,
            103,
        )

    def test_solution_part2_real_data(self):
        dataReal = solution.get_input_data("src/Year_2026/Ex_2_Fulminating_Farmland/input.txt")
        solutionPart2_RealData = solution.solution_part_2(dataReal)
        self.assertEqual(
            solutionPart2_RealData,
            6109,
        )


if __name__ == "__main__":
    unittest.main()

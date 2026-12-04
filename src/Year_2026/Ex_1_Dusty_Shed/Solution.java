package Year_2026.Ex_1_Dusty_Shed;

import java.io.File;
import java.io.FileNotFoundException;
import java.util.*;

public class Solution {
    public static void main(String[] args) throws FileNotFoundException {
    }
    public static List<Integer> getInputData(String path) throws FileNotFoundException {
        File input = new File(path);
        Scanner myReader = new Scanner(input);

        var list1 = new ArrayList<Integer>();

        while (myReader.hasNextLine()) {
            String line = myReader.nextLine();
            Integer number=Integer.parseInt(line);
            list1.add(number);
        }
        myReader.close();
        return list1;
    }

    static long solutionPart1(List<Integer> nums) {
        var sorted = getFreqList(nums);

        long res = (long) sorted.get(0).getKey() * sorted.get(1).getKey() * sorted.get(2).getKey();

        return res;
    }

    private static List<Map.Entry<Integer, Integer>> getFreqList(List<Integer> nums) {
        var numToFreq = new TreeMap<Integer, Integer>();

        for (var num : nums) {
            numToFreq.putIfAbsent(num, 0);
            numToFreq.put(num, numToFreq.get(num) + 1);
        }

        var sorted = numToFreq.entrySet().stream().sorted((a, b) -> b.getValue() - a.getValue()).toList();
        return sorted;
    }

    static long solutionPart2(List<Integer> nums){
        var freq=getFreqList(nums);

        int res=freq.get(freq.size()-1).getKey()*freq.get(freq.size()-2).getKey()*freq.get(freq.size()-3).getKey();

        return res;
    }
}

class Solution {
    public int longestConsecutive(int[] nums) {
        if (nums == null || nums.length == 0) {
            return 0;
        }
        Set<Integer> set = new HashSet<>();

        for (int i = 0; i < nums.length; i++){
            set.add(nums[i]);
        }
        int result = 1;

        for (int a : set) {
            if (set.contains(a - 1)) continue;

            int curr = 1;
            int x = a;
            while (set.contains(x + 1)) { curr++; x++; }
            result = Math.max(curr, result);
        }
        return result;
    }
}

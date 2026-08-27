class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        d = {}
        for i, ch in enumerate(nums):
            if ch in d:
                return [d[ch],i]
            d[target - ch] = i
        return []
        
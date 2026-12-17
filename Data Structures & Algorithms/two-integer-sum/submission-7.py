class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}

        for i,j in enumerate(nums):
            val = target - j
            if val in seen:
                return [nums.index(val), i]
            seen[j] = val
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        import math
        seen = {}

        for num in nums:
            seen[num] = target - num
        # print(seen)
        for key in seen:
            val = seen[key]
            if val in seen and (val != key or nums.count(key) > 1):
                num1 = nums.index(key)
                nums[num1] = float('inf')
                return [num1, nums.index(val)]

        
        # return [0,1]
            
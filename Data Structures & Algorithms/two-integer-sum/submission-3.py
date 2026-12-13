class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        ref = {}
        for i, num in enumerate(nums):
            diff = target - num
            if diff in ref:
                return [ref[diff], i]
            ref[num] = i

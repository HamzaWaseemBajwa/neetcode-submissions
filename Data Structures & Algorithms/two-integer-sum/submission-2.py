class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        ref = {}
        for i in range(len(nums)):
            ref[nums[i]] = i
        
        for i in range(len(nums)):
            diff = target - nums[i]
            j = ref.get(diff, None)
            if not j:
                continue
            if i != j:
                return [i, j]
        
class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        if len(nums) == 0:
            return False
        if len(nums) == 1:
            return False
        if len(nums) == 2:
            return nums[0] == nums[1]
        checked = set()
        for num in nums:
            if num in checked:
                return True
            checked.add(num)
        return False
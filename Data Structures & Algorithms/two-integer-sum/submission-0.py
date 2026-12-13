class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        size = len(nums)
        if size == 2 and nums[0] + nums[1] == target:
            return [0, 1]
        lookup_map = {}
        for i in range(size):
            current_value = nums[i]
            lookup_value = target - current_value
            if lookup_value in lookup_map:
                lookup_index = lookup_map[lookup_value]
                return [lookup_index, i]
            if current_value not in lookup_map:
                lookup_map[current_value] = i
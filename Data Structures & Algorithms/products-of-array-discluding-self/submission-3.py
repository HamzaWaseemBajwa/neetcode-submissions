class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefixProducts = {0 : 1}
        for i in range(1, len(nums)):
            prefixProducts[i] = prefixProducts[i - 1] * nums[i - 1]

        postfixProducts = {len(nums) - 1: 1}
        for i in range(len(nums) - 2, -1, -1):
            postfixProducts[i] = postfixProducts[i + 1] * nums[i + 1]

        result = []
        for i in range(0, len(nums)):
            result.append(prefixProducts[i] * postfixProducts[i])

        return result
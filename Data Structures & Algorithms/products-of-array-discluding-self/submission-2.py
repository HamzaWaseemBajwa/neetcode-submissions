class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)

        prefix = [0] * n
        prefix[0] = 1
        for i in range(1, n):
            prefix[i] = prefix[i - 1] * nums[i - 1]

        postFix = [0] * n
        postFix[n - 1] = 1
        for j in range(n - 2, -1, -1):
            postFix[j] = postFix[j + 1] * nums[j + 1]
        
        result = [0] * n
        for k in range(n):
            result[k] = prefix[k] * postFix[k]

        return result
            
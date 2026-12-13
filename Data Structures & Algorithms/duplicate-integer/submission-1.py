class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        numReference = set()
        for num in nums:
            if num in numReference:
                return True
            numReference.add(num)
        return False
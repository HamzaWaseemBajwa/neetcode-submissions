class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        frequencyMap = defaultdict(int)
        for num in nums:
            frequencyMap[num] += 1
        frequencyArray = [[] for _ in range(len(nums) + 1)]
        for key in frequencyMap:
            frequencyArray[frequencyMap[key]].append(key)
        result = []
        for elements in reversed(frequencyArray):
            if len(elements) != 0:
                result.extend(elements)
                k -= len(elements)
                if k == 0:
                    break
        return result
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        frequencyMap = defaultdict(int)
        for num in nums:
            frequencyMap[num] += 1
        sortedFrequencyMap = dict(sorted(frequencyMap.items(), key = lambda item: item[1], reverse=True))
        result = []
        i = 0
        for key in sortedFrequencyMap:
            result.append(key)
            i += 1
            if i == k:
                break
        return result
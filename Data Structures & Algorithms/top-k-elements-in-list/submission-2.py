class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # Build frequency map
        frequencyMap = {}
        for num in nums:
            if num not in frequencyMap:
                frequencyMap[num] = 0
            frequencyMap[num] += 1

        # Build inverse frequency map 
        inverseFrequencyMap = {}
        for num, freq in frequencyMap.items():
            if freq not in inverseFrequencyMap:
                inverseFrequencyMap[freq] = []
            inverseFrequencyMap[freq].append(num)

        # Get top K elements
        topKElements = []
        for i in range(len(nums), 0, -1):
            num
            topKElements.extend(inverseFrequencyMap.get(i, []))
            if len(topKElements) == k:
                return topKElements

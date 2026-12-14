class Solution:
    def topKFrequent(self, nums, k):
        # 1. Build frequency map
        frequency_map = {}
        for num in nums:
            if num not in frequency_map:
                frequency_map[num] = 0
            frequency_map[num] = frequency_map[num] + 1

        # 2. Build inverse frequency map: count -> list of numbers
        inverse_frequency_map = {}
        for num in frequency_map:
            freq = frequency_map[num]
            if freq not in inverse_frequency_map:
                inverse_frequency_map[freq] = []
            inverse_frequency_map[freq].append(num)

        # 3. Collect top k elements from highest possible frequency down to 1
        top_k_elements = []
        for i in range(len(nums), 0, -1):
            if i in inverse_frequency_map:
                bucket = inverse_frequency_map[i]
                for j in range(len(bucket)):
                    top_k_elements.append(bucket[j])
                    if len(top_k_elements) == k:
                        return top_k_elements

        return top_k_elements
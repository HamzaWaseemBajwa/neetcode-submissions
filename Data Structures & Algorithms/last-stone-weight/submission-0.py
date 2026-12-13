class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        if len(stones) == 1:
            return stones[0]
        while len(stones) > 1:
            max_1 = 0
            max_1_idx = -1
            max_2 = 0
            max_2_idx = -1
            for i in range(len(stones)):
                if stones[i] >= max_1:
                    max_2 = max_1
                    max_2_idx = max_1_idx
                    max_1 = stones[i]
                    max_1_idx = i
                elif stones[i] > max_2 and stones[i] != max_1:
                    max_2 = stones[i]
                    max_2_idx = i
            if max_1_idx > max_2_idx:
                stones.pop(max_1_idx)
                stones.pop(max_2_idx)
            else:
                stones.pop(max_2_idx)
                stones.pop(max_1_idx)
            if max_1 == max_2:
                continue
            else:
                stones.append(max_1 - max_2)
        if len(stones) == 1:
            return stones[0]
        else:
            return 0
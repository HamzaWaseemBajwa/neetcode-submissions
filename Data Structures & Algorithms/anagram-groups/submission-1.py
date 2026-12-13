from typing import List



class Solution:
    ALL_CHARS = "abcdefghijklmnopqrstuvwxyz"

    def buildInitialCountMap(self):
        countMap = {}
        for char in Solution.ALL_CHARS:
            countMap[char] = 0
        return countMap

    def getStringKey(self, s):
        if len(s) == 0:
            return ""
        if len(s) == 1:
            return s + str(1)
        countMap = self.buildInitialCountMap()
        for char in s:
            countMap[char] += 1
        key = ''
        for char in Solution.ALL_CHARS:
            if countMap[char] > 0:
                key += char + str(countMap[char])
        return key

    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        if len(strs) == 1:
            return [strs]
        referenceMap = {}
        for s in strs:
            key = self.getStringKey(s)
            if key not in referenceMap:
                referenceMap[key] = []
            referenceMap[key].append(s)
        return list(referenceMap.values())

class Solution:
    def getStringKey(self, s):
        countList = [0] * 26
        for char in s:
            countList[ord(char) - ord('a')] += 1
        key = ''
        for i in range(26):
            key += str(countList[i]) + '#'
        return key

    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        referenceMap = {}
        for s in strs:
            key = self.getStringKey(s)
            if key not in referenceMap:
                referenceMap[key] = []
            referenceMap[key].append(s)
        return list(referenceMap.values())
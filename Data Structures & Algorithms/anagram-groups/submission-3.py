class Solution:
    BASE = ord("a")

    def getStringKey(self, s):
        countList = [0] * 26
        for char in s:
            countList[ord(char) - self.BASE] += 1
        keyParts = []
        for i in range(26):
            keyParts.append(str(countList[i]))
            keyParts.append('#')
        return "".join(keyParts)

    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        referenceMap = {}
        for s in strs:
            key = self.getStringKey(s)
            if key not in referenceMap:
                referenceMap[key] = []
            referenceMap[key].append(s)
        return list(referenceMap.values())
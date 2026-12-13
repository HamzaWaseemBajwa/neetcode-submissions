class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        if len(s) != len(t):
            return False
        
        if len(s) == 1 and len(t) == 1:
            return s[0] == t[0]
        
        s_referenceMap = {}

        for char in s:
            if char not in s_referenceMap:
                s_referenceMap[char] = 0
            s_referenceMap[char] += 1

        for char in t:
            if char not in s_referenceMap:
                return False
            s_referenceMap[char] -= 1
            if s_referenceMap[char] == -1:
                return False
            
        for value in s_referenceMap.values():
            if value != 0:
                return False
        return True 
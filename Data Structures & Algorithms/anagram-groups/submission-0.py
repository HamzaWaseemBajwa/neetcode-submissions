class Solution:
    def getStringKey(self, s: str):
        charArr = [0] * 26
        for c in s:
            charArr[ord(c) - ord('a')] += 1
        return tuple(charArr)

    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        result_dict = {}
        for str in strs:
            key = self.getStringKey(str)
            if key in result_dict:
                result_dict[key].append(str)
            else:
                result_dict[key] = [str]
        result = []
        for value in result_dict.values():
            result.append(value)
        return result
class Solution:
    def getStringKey(self, s):
        count_list = [0] * 26
        base = ord("a")
        for char in s:
            idx = ord(char) - base
            count_list[idx] = count_list[idx] + 1

        parts = []
        for i in range(26):
            parts.append(str(count_list[i]))
            parts.append("#")
        return "".join(parts)

    def groupAnagrams(self, strs):
        reference_map = {}
        for s in strs:
            key = self.getStringKey(s)
            if key not in reference_map:
                reference_map[key] = []
            reference_map[key].append(s)

        result = []
        for group in reference_map.values():
            result.append(group)
        return result
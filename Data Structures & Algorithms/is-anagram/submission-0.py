class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        char_map = {}
        # iterate though s
        for char in s:
            if char not in char_map:
                char_map[char] = 1
            else:
                char_map[char] += 1
        # iterate thorough t
        for char in t:
            if char not in char_map:
                return False
            else:
                if char_map[char] == 0:
                    return False
                char_map[char] -= 1
                if char_map[char] == 0:
                    char_map.pop(char, None)
        return len(char_map) == 0
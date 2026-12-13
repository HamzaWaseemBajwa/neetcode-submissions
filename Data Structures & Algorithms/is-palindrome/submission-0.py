class Solution:
    def isPalindrome(self, s: str) -> bool:
        def isAlphaNum(c: str) -> bool:
            try:
                return c.isalnum()
            except:
                return False

        l = 0
        r = len(s) - 1

        while l <= r:
            while not isAlphaNum(s[l]) and l < r:
                l += 1
            while not isAlphaNum(s[r]) and l < r:
                r -= 1
            if s[l].lower() != s[r].lower():
                return False
            l += 1
            r -= 1

        return True
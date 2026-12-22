class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False 
        s = Counter(s)
        t = Counter(t)

        for k in s:
            if s[k] != t[k]:
                return False
        return True 
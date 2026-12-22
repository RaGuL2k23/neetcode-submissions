from collections import Counter
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False 
        ss = Counter(s)
        tt = Counter(t)

        for ch in ss :
            if ss[ch] != tt[ch]:
                return False 
        return True 
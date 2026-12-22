class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> List[str]:
        wordSet = set(wordDict)

        n = len(s)
        res = []
        def rec(i,arr=[]):
            if i == n :
                res.append(" ".join(arr))
                return 

            split = ''
            for st in range(i, n):
                split+= s[st]
                if split in wordSet:
                    rec(st+1,arr+[split])
        rec(0,[])
        return res 


class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        
        st = set(wordDict)
        n = len(s)
        memo = {}
        def rec(i):
            if i == n :
                return True 
            if i in memo:
                return memo[i] 


            for j in range(i+1 , n+1):
                ch = s[i:j]
                if ch in st:
                    if rec(j) :
                        memo[i] = True 
                        return memo[i] 
                    
            memo[i] = False 
            return False 
        return rec(0)


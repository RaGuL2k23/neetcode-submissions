class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        

        st = set(wordDict) 


        memo = {}
        def rec(i): # O(n)*n => n square 
            if i in memo:
                return memo[i]
            if i == len(s):
                return True 

            for j in range(i+1,len(s)+1):
                substr = s[i:j] 
                if substr in st :
                    print(substr,j)
                    res = rec(j)
                    if res:
                        memo[j] = True # reaching this index will return true for u              
                        return True 
                    else:
                        memo[j] = False # reaching returns false 
                         
            return False
        return rec(0)
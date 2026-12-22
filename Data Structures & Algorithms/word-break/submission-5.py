class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        l = len(s)
        dp = [False] * (l + 1)
        dp[l] = True 
        for i in range(l-1 , -1 , -1 ):
            for w in wordDict:
                if i + len(w) > l or w[0] != s[i] :
                    continue 
                if s[i:i+len(w)] == w :
                    dp[i] = dp[i+len(w)]
                if dp[i] :
                    break 
        print(dp)
        return dp[0]

















        # exact split should exist in worddict else -1 
        # l = len(s)
        # dp = [False] * (l + 1 )
        # dp[l] = True 
        # for i in range(l-1,-1 , -1) :
        #     for w in wordDict:
        #         if i + len(w) > l:
        #             continue 
        #         if s[i:i+len(w)] == w :
        #             dp[i] = dp[i+len(w)]
        #         if dp[i] :
        #             break 
        # return dp[0]
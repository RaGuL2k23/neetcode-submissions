class Solution:
    def numDecodings(self, s: str) -> int:
        dp = {len(s): 1 }
        def dfs(i):
            if i in dp:
                return dp[i] 
            if s[i] == '0':
                return 0 
            
            res = dfs(i + 1 ) 
            if ( 
                (i + 1) < len(s ) and( s[i ] == '1' or (s[i] =='2' and s[i+1] <= '6'))
            ):
                res += dfs( i + 2 ) 
            dp[i] = res 
            return res 
        return dfs(0)
        # prev , cur = 0 , 1 
        # S = len(s)
        # for i in range(S):
        #     next = 0 
        #     if s[i] != '0':
        #         next  = cur 
             

        #     if i > 0 and s[i-1] != '0' and ( s[i-1] == '1' or (s[i-1] == '2' and s[i] <='6') ):
        #         next  +=  prev 

        #     prev , cur = cur , next 
        #     print(prev ,cur )
        # return cur 
class Solution:
    def countBits(self, n: int) -> List[int]:
        # idea 
        # write binary rep from 1 - 8 
        # u will find pattern for 1 count 
        #         Decimal  Binary
        # 0        0000
        # 1        0001 1 + dp[i - 1] (i.e dp[0])  i  = 1
        # 2        0010 1 + dp[i - 2] i = 2
        # 3        0011 1 + dp[i - 2] i = 3
        # 4        0100 1 + dp[i - 4 ]  ofst*2 == i = 4
        # 5        0101 1 + dp[i - 4 ]
        # 6        0110 1 + dp[i - 4 ]
        # 7        0111 1 + dp[i - 4 ]
        # 8        1000 1 + dp[i - 8]
        dp = [0]*(n+1)
        offset = 1 
        for i in range(1,n+1):
            if i == offset*2 :
                offset = i 
            dp[i] = 1 + dp[i - offset]
            
        return dp 
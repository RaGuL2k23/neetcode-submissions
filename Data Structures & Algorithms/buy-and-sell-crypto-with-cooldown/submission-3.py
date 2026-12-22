class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        dp = cache = {}

        def backtrack(i , buy) :
            if i >= len(prices):
                return 0 
            if (i, buy) in dp: 
                return dp[(i,buy)] 
            
            wait =    backtrack(i+1 , buy) 

            if buy :
                # either buy it or wait 
                buy_op =  -prices[i] + backtrack(i+1, not buy )
                dp[(i,buy)]   =   max(buy_op , wait)

            else:
                # either sell it (ps cooldown included) or wait 
                sell = prices[i] + backtrack(i+2 , not buy )
                dp[(i,buy)]  =  max(sell , wait)            
                
            return dp[(i, buy)]

        return backtrack(0 , True)
class Solution:
    def change(self, amount:  [int], coins: int) -> int:
        # if not coins or amount < 0:
        #     return -1
        
        dp = [0]*(amount+1)
        dp[0] = 1 # 0 is alowasy achievalbe 
        for coin in coins:
            # 3 - 3 = 0 therfore dp[0] = 0 + 3val  = 1 coin need to get 3 
            # print(dp)
            for i in range(coin , amount+1):
                # if dp[i-coin] != None   :
                  
                
                dp[i]+=dp[i-coin] 
                 
           
        return dp[amount]
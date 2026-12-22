class Solution: 
    
    def maxCoins(self, nums: List[int]) -> int:
        nums = [1]+nums+[1]
        dp = [[-1]*(len(nums)+1) for _ in range(len(nums)+1)]
        # what if the current balloon is 
        def dfs(l , r ):

            if l > r :
                return 0 

            if dp[l][r] != - 1 :
                return dp[l][r] 
            dp[l][r] = 0 
            for i in range(l,r+1):
                coins = nums[l-1] * nums[i] * nums[r+1]

                coins += dfs(l,i-1) + dfs(i+1,r) # go to left and right su array 
                # remember we are popping the current element last therefore in subproblems it is implicitly present and acced by (L , R) pinters          
                
                dp[l][r] = max(coins , dp[l][r])

            return dp[l][r]
        return dfs(1,len(nums)-2 )
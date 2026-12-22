class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        # dp actaully a 2d space but optimised for 1 
        # imagine if u use 0 element there is 1 poss to get sum 0 so dp[0][0]] = 1 
        
        dp = defaultdict(int)
        dp[0] = 1 # 1 way to reach sum of 0  
        for i in range(len(nums)):
            next_dp =  defaultdict(int)
            for cur_sum , count in dp.items():
                next_dp[cur_sum + nums[i] ] += count  
                next_dp[cur_sum - nums[i] ] += count  
            dp = next_dp 
        return dp[target]
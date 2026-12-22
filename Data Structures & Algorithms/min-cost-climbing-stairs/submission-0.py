class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        N = len(cost)
        def dfs(i):
            if i >= N :
                return 0 
            
            return cost[i] + min(dfs(i+1) , dfs(i+2))
        return min ( dfs(0) , dfs(1))
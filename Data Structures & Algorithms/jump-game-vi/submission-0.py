class Solution:
    def maxResult(self, nums: List[int], k: int) -> int:
        
        n = len(nums)
        # def findMax(j,tot):
        #     for i in range(j,n):
        #         total = nums[i]
        #         for jump in range(1,k+1):
        #             new_index = jump + i 
        #             if new_index >= n :
        #                 break 
        dp = [0 for _ in range(n)]
        dp[0] = nums[0] 
        q = deque([0])
        for i in range(1,n): 
            while q and q[0] < i-k :
                q.popleft()
            dp[i] = nums[i] +  dp[q[0]]
            while q and  dp[q[-1]] <= dp[i]:
                q.pop()
            q.append(i)

        # print(dp) 
        #[0 1 ]
        return dp[n-1] 


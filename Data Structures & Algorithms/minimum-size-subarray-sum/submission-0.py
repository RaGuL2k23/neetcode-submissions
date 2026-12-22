class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        n = len(nums)

        l = tot =  0 
        count = 0 
        ans = n+1
        for r , no in enumerate(nums):
            tot += no 
            count += 1 

            while l <= r and tot >= target :
                ans = min(ans , count)
                tot -= nums[l] 
                count -= 1 
                if l == r :
                    break 
                l+=1 
        
        if ans == n + 1 :
            return 0 
        return  ans 


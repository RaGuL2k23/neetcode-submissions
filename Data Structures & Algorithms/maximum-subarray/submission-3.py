class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        tot = 0 
        max_sum = nums[0]
        for i in range(len(nums)):
            tot = max(tot + nums[i] , nums[i])
            max_sum = max(max_sum , tot)
        return max_sum 
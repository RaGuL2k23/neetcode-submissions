class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        res = 0 
        for no in nums:
            res ^= no 

        for i in range(len(nums)+ 1):
            res ^= i 
        
        return res 
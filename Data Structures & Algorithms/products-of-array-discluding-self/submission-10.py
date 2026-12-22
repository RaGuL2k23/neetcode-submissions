class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        pre = pos = 1 

        n = len(nums)
        res = [1] * n 
        
        for i in range(n):
            res[i] *= pre 
            pre *= nums[i]
        for i in range(n-1,-1,-1):
            res[i] *= pos 
            pos *= nums[i]
        
        return res 


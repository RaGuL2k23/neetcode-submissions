class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        pre = pos = 1 

        n = len(nums)
        res = [1] * n 
        
        for i in range(n):
            res[i] = pre 
            pre *= nums[i]
        print(res)
        for j in range(n-1 , -1 , -1 ):
            res[j] *= pos 
            pos *= nums[j]
        return res 


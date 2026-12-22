class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        pre = pos = 1 
        n = len(nums)
        res = [1] * n # [1,1,2,8,48] [48,48, 24, 6, 1]
        #[1,1,2,8]
        #[  8]
        for i in range(n): # calc prefix 1st
            no = nums[i]
            res[i] = pre
            pre *= no  
        for j in range(n-1 , -1 , -1 ):
            no = nums[j]
            res[j] *= pos 
            pos *= no 
        return res 
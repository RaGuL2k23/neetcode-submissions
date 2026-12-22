class Solution:
    def subsetXORSum(self, nums: List[int]) -> int:
        
        n = len(nums)
        self.res = 0 
        def rec(i,tot=0):
            if i == n :
                self.res += tot 
                return 
            
            rec( i+1 , tot ^ nums[i] )
            rec(i+1,tot)
        rec(0)
        return self.res 
            
            
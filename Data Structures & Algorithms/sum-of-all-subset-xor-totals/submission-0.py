class Solution:
    def subsetXORSum(self, nums: List[int]) -> int:
        
        n = len(nums)
        tot = 0 
        for i in range( 1 << n):
            sub_tot = 0
            for j in range(n):
                if i & 1 << j :
                    sub_tot ^= nums[j]
            tot += sub_tot
                    

        return tot 
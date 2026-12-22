class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        res = max(nums)
        curMin , curMax = 1 , 1 
        for no in nums :
            tmp = curMax * no 
            curMax = max( no ,tmp , curMin * no  )
            curMin = min( no ,tmp, curMin * no )
            res = max(res , curMax)
        return res 
        
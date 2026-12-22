class Solution:
    def splitArray(self, nums: List[int], k: int) -> int:
        low = max(nums) 
        high = low * len(nums)
        res = low 

        while low <= high :
            req_sum = (low + high) // 2 

            splits = 1 
            tot = 0 

            for no in nums:
                if tot + no > req_sum :
                    splits += 1
                    tot = 0 
                tot += no 
            if splits <= k :
                high = req_sum - 1 
                res = req_sum
            else:
                low = req_sum + 1  
        return res 

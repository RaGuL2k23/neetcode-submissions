class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        # represent bin index as no 
        # eg 1000 represent 3 , 0001 is 0  
        total_sum = sum(nums)
        if total_sum % 2 == 1:
            return False    

        target = total_sum // 2 

        dp =  1 # rep 0 sum is possible 
        
        for n in nums:
            dp = dp | dp << n      # ex n is 2 means 10 or 1 => 11 so target 1 also possible
            print(bin(dp)[2:])

        return True if  dp & 1 << target else False
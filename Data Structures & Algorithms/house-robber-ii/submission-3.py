class Solution:
    def rob(self, nums: List[int]) -> int:
        

        # [ rob1 , rob2 , n , n+1 , ...]   from this to sequence be like 
        # ['skip rob1' ,(rob2) rob1 , (n) rob2  , (n+1) n , ...  ]
        return max(nums[0] , self.helper(nums[1:]) , self.helper(nums[:-1]))
        
    def helper(self, nums):
        rob1 , rob2 = 0 , 0 
        for no in nums:
            n = max(no + rob1 , rob2 )  # n = ...
            rob1 = rob2 
            rob2 = n
        val2 = rob2 
        return rob2
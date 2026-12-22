class Solution:
    def rob(self, nums: List[int]) -> int:
        rob1 , rob2 = 0 , 0 

        # [ rob1 , rob2 , n , n+1 , ...]   from this to sequence be like 
        # ['skip rob1' ,(rob2) rob1 , (n) rob2  , (n+1) n , ...  ]
        for no in nums[1:]:
            n = max(no + rob1 , rob2 )  # n = ...
            rob1 = rob2 
            rob2 = n
        val1=  rob2 
        rob1 , rob2 = 0 , 0 

        # [ rob1 , rob2 , n , n+1 , ...]   from this to sequence be like 
        # ['skip rob1' ,(rob2) rob1 , (n) rob2  , (n+1) n , ...  ]
        for no in nums[:-1]:
            n = max(no + rob1 , rob2 )  # n = ...
            rob1 = rob2 
            rob2 = n
        val2 = rob2 
        return max(nums[0] , val1 , val2)
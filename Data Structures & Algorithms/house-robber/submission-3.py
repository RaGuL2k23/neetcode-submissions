class Solution:
    def rob(self, nums: List[int]) -> int:
        rob1 , rob2 = 0 , 0 

        # [ rob1 , rob2 , n , n+1 , ...]   from this to sequence be like 
        # ['skip rob1' ,(rob2) rob1 , (n) rob2  , (n+1) n , ...  ]
        n = len(nums)
        rob = [0] * (n + 2)
        for i in range(n-1 , -1 , -1 ):
            rob[i] =  max(nums[i] + rob[i+2] , rob[i+1])
        return rob[0]

        # for no in nums:
        #     temp = max( no + rob1 , rob2) 
        #     rob1 = rob2 
        #     rob2 = temp
        # return temp 
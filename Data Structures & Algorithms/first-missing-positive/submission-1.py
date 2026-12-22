class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        
        n = len(nums)
        for i in range(n):
          
          
          while 1 <= nums[i] <= n-1 and nums[i] != nums[nums[i] - 1] :
              target_idx = nums[i] - 1 

              nums[target_idx] , nums[i] = nums[i] , nums[target_idx]
        for i in range(n):
            if nums[i] != i+1:
              return i+1
        return n+1 



        
class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        k = i = 0 
        n = len(nums)

        while i < n :
            if i+1 < n and nums[i] == nums[i+1] :
                i+=1
            else:
                nums[k] = nums[i]
                
                k+=1
                i+=1
        return k

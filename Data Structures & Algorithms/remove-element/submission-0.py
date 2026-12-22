class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        n = len(nums)
        count = 0 
        i = 0 
        j = n - 1 
        while i <= j :
            if nums[i] == val :
                count += 1 

                nums[i] = nums[j]
                # nums[j] = -1
                j-=1
            else:
                i+=1 
        k = n  - count 
        return k


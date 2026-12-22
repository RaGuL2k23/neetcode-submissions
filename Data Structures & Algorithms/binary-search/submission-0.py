class Solution:
    def search(self, nums: List[int], target: int) -> int:
        st = 0 
        end = len(nums)  
        while st < end :
            mid = (st+end) // 2 

            if nums[mid] == target:
                return mid
            elif nums[mid] > target:
                end = mid  
            else:
                st = mid + 1 
            
        return -1 
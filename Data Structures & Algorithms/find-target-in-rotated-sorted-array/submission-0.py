class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l , r = 0 , len(nums) -1 
        while l <= r :
            m = mid = (l+r) // 2 
            if nums[m] == target :
                return m 
            elif nums[l] <= nums[m]:
                if nums[l] <= target <= nums[m]:
                    r= mid -1 
                else:
                    l = mid + 1 
            else:
                if nums[m] <= target <= nums[r]:
                    l = mid + 1 
                else:
                    r = mid - 1 
        return -1 
class Solution:
    def findMin(self, nums: List[int]) -> int:
        n = len(nums)
        left = 0 
        right = n - 1
        mine = nums[left]
        while left <= right:
            if nums[left] < nums[right]:
                return min(nums[left] , mine)
            mid = (left + right) // 2 
            mine = min(mine , nums[mid])
            print(nums[left]  , nums[mid] , left , mid , right)
            if nums[left] <= nums[mid]: # smaller will be on right side 
                left  =  mid + 1 
            else:
                right = mid - 1 
        return mine 


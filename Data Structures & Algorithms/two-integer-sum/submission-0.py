class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        obj = {}
        for i, no in enumerate(nums):
            need = target - no 
            if need in obj:
                return sorted([obj[need] , i])
            obj[no] = i 
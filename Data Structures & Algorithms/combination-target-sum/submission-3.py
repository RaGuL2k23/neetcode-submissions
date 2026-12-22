class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        
        ans = []

        n = len(nums)
        def rec(i,tot=0,arr=[]):
            
            if tot == target:
                ans.append(arr)
                return 
            if i == n  :
                return

            no = nums[i]

            if tot + no <= target:
                rec(i , tot+no , arr + [no])
            rec(i+1,tot , arr)
        rec(0)
        return ans 
            
            
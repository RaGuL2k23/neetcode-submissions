class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        subset = []
        l = len(nums)
        res = []
        def dfs(i) :
            if i == l:
                res.append( subset.copy() )
                return

            subset.append( nums[i] )
            dfs(i+1)
            subset.pop()
            while i+1 < l and nums[i+1] == nums[i]:
                i+=1
            dfs(i+1)
        dfs(0)
        return res

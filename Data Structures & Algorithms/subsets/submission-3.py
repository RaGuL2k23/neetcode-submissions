class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        self.ans = []

        n = len(nums)
        def rec(i,arr=[]):
            if i == n :
                self.ans.append(arr)
                return
            rec(i+1,arr)
            rec(i+1,arr+[nums[i]])
        rec(0)

        return self.ans             

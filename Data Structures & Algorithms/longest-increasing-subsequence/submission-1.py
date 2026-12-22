import bisect 
class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        res = [] 
        for i,no in enumerate(nums):
            if not res or res[-1] < no :
                res.append(no)
            elif res[-1] > no :
                ind = bisect.bisect_left(res,no)
                print(ind , no , res)
                res[ind] = no
        print(res)
        return len(res)
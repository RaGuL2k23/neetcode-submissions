class Solution:
    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
        
        n = len(nums)
        used = [False]*n
        res = []
        nums.sort()
        def rec(arr=[]):
            if len(arr) == n :
                res.append(arr)
                return 

            for j in range(n):
                if used[j] :
                    continue
                if j > 0 and nums[j] == nums[j-1] and not used[j-1]:
                    continue 
                used[j] = True 
                rec(arr + [ nums[j]])
                used[j] = False 
        rec()

        return res



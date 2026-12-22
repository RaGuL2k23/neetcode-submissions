class Solution:
    def canJump(self, nums: List[int]) -> bool:
        obj = memo = {} 
        def dfs(i):
            if i in obj:
                return obj[i]
            if i >= len(nums) -1 :
                return True 
            if nums[i] == 0 :
                return False 
            end = min (len(nums) , i + nums[i] + 1 )
            for j in range(i+1 ,end):
                if dfs(j):
                    obj[i] = True 
                    return True 

            obj[i] = False
            return False

        return dfs(0)

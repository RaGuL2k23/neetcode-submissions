class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        ans = []
        cur = []
        l = len(nums)
        def dfs(i, cur , tot):
            if tot == target :
                ans.append(cur.copy())
                return 
            if i  == l or tot > target:
              return
            
            # go through left side of tree / keep adding same no 
            nums[i]
            cur.append(nums[i])
            dfs(i, cur , nums[i]+tot)

            #skip adding same element , go to next start a subtree from there
            cur.pop()
            dfs(i+1 , cur , tot)

        dfs(0, cur ,0 )
        return ans 
        
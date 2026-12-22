class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        pre = 1 
        pos = 1 
        ans = [1]
        for i in range(len(nums)-1):
            pre*= nums[i]
            ans.append(pre)
        for j in range(len(nums)-1 , 0 , -1):
            no = nums[j]
            pos *= no 
            ans[j-1]*= pos
        return ans 
        
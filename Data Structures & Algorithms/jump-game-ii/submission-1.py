class Solution:
    def jump(self, nums: List[int]) -> int:
        farthest = 0 
        l = r= count = 0 
        while r < len(nums) -1 : # till last before indexes
            # do bfs 
            for i in range(l, r+1):
                farthest = max (farthest, i + nums[i]) # from cur index to farthest possible neighbors 
            l = r+1 
            r = farthest
            count += 1
        return count 

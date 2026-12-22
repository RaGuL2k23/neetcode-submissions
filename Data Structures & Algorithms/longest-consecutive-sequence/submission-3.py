class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        st = set(nums)
        mx = 0 
        for no in nums:
            count = 0 
            while count + no in st:
                count += 1 
                mx = max(mx , count)
            
        return mx 
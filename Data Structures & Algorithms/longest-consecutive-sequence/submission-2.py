class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        st = set(nums)
        res = 0 
        for no in st :
            if no + 1 in st:
                continue 
            count = 1 
            while no - count in st:
                count += 1 
            res = max(res , count )
        return res 
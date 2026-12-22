class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        st = set(nums)
        max_c = 0 
        for no in st:
            if no+1 in st:
                continue 
            count = 1 #min possible value 
            while no-count in st :
                count += 1  
            max_c = max(max_c , count)

        return max_c 

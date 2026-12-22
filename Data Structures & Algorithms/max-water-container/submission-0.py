class Solution:
    def maxArea(self, heights: List[int]) -> int:
        i = 0 
        j = len(heights) -1 
        m = 0 
        while i < j :
            width = j-i
            area = width * min(heights[j] , heights[i])
            if heights[i] < heights[j]:
                i+=1 
            else:
                j-=1 
            m = max(m,area)
        return m 
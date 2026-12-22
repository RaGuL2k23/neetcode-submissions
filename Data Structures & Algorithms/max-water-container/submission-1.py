class Solution:
    def maxArea(self, heights: List[int]) -> int:
        i = 0 
        j = len(heights) -1 
        m = 0 
        while i < j :
            length = min(heights[j] , heights[i])
            width = (j-i)
            m = max(m,width*length)
            if heights[j] < heights[i]:
                j-=1
            else:
                i+=1
        return m 
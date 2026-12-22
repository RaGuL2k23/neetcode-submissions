class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = [] 
        maxe = heights[0] 

        for i , h in enumerate(heights):
            start = i 
            while stack and h < stack[-1][-1] :
                idx , val = stack.pop()
                width = (i - idx)
                area = width * val 
                maxe = max(maxe , area)
                start = idx 

            stack.append((start ,h))
        
        for i , h in stack:
            area  = h * (len(heights) - i ) 
            maxe = max(area , maxe)
        return maxe 

class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = [] 
        max_val = heights[0]
        for i , no in enumerate(heights):
            start = i 
            while stack and  no < stack[-1][1]  :
                
                ind , val = stack.pop()
                width = i - ind 
                area = val * width 
                max_val = max(max_val , area)
                start = ind # this extending backwards till valid index possible 
                # we are pushing start for cur no
            stack.append((start , no ))
        
        for i  , h in stack:
            area = h * (len(heights) - i )
            max_val = max(max_val , area)
        
        return max_val 
        
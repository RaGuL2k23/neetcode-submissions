class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        heights.append(0)
        stack = []
        maxe = 0 
        for i , height in enumerate(heights):
            start = i 
            while stack  and height < stack[-1][-1]:
                idx, val = stack.pop()
                start = idx 
                width = i - idx 
                ans = width * val 
                maxe = max(maxe , ans )
                
            stack.append((start , height))

        return maxe 
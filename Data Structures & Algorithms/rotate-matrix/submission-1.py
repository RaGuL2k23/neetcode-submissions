class Solution:
    def rotate(self, matrix:  [ [int]]) -> None: 
        n = len(matrix)
        top, bottom = 0, n - 1
        left, right = 0, n - 1
        
        while left < right and top < bottom:
            for i in range(right - left): 
              
                top_left = matrix[top][left + i]
                matrix[top][left + i]  =  matrix[bottom - i ][left]
                 
                
                matrix[bottom - i ][left] = matrix[bottom][right - i] 
    
                matrix[bottom][right - i] = matrix[top + i][right]
                matrix[top + i ][right] = top_left
            
            top += 1 
            bottom -= 1
            left += 1
            right -= 1
    
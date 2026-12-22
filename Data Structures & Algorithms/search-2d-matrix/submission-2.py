class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        m , n = len(matrix) , len(matrix[0])
        top = 0
        left = 0

        
        while top < m and left < n and  matrix[top][n-1] < target:
            top += 1 
        
        while left < n and top < m  and  matrix[top][left] < target:
            left += 1 
            
        # print(top , left )
        if left < n and top < m and matrix[top][left] == target:
            return True 

        return False 
        
            
            

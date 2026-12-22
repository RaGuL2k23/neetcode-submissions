from typing import List 
class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        res = [] 
        # l , r = 0 , len(matrix) - 1 
        n , m = len(matrix) , len(matrix[0])
        start_row = 0 
        start_col =  0 
        end_row = n - 1
        end_col = m - 1 
        while start_row <= end_row and start_col <= end_col :
            for i in range( start_col , end_col + 1):
                res.append(matrix[start_row][i])
            
            start_row += 1 
            
            for i in range(start_row , end_row + 1):
                res.append(matrix[i][end_col])
                
            end_col -= 1 
            if start_row <= end_row:
                for i in range(end_col , start_col - 1 , -1 ):
                    res.append( matrix[end_row][i] )

                end_row -= 1 
            if start_col <= end_col:
                for i in range(end_row , start_row - 1 , -1 ):
                    res.append( matrix[i][start_col] )

                start_col += 1 
            
        
        return res
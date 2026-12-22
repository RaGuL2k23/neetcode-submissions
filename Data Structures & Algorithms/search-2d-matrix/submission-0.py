class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        
        m , n = len(matrix) , len(matrix[0])

        row_st  = 0 
        row_end = m 
        target_row_index = None
        while row_st < row_end:
            mid = (row_st + row_end ) // 2  
            starting = matrix[mid][0]
            ending = matrix[mid][-1] 
            if starting <= target <= ending:
                target_row_index = mid 
                break 
            elif starting > target:
                row_end = mid  # reduce 
            else:
                row_st = mid + 1  
        if   target_row_index is None  :
            return False
        

        target_row = matrix[target_row_index]
        print(target_row, target_row_index)
        low = 0
        high = n 
        while  low < high :
            mid = (low + high) // 2 
            if target_row[mid] == target:
                return True  
            elif target_row[mid] < target:
                low = mid + 1 
            else:
                high = mid 
        return False  
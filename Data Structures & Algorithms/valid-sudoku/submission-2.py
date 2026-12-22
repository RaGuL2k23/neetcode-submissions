class Solution:
    def isValidSudoku(self, board) -> bool:
        # for i in range(0,9,3):
        zip_board = list(zip(*board))
        for i in range(9):
            
            row = list(filter(lambda x:  x != '.', board[i] ))
            row_set = set(row )
            
            if len(row_set) != len(row):
                return False
            col = list(filter(lambda x:  x != '.', zip_board[i]))
            col_set = set(col)
            
            if len(col_set)  != len(col) :
                return False 
        for r in range(0,9,3):
            
            for i in range(0,9,3):
                nums = set()  
                
                
                for j in range(i,i+3):
                    
                        
                        for k in range(3): 
                            no = board[k+r][j] 
                            if  no  != '.':
                                if no in nums:  
                                    return False
                                else:
                                    nums.add(board[r+k][j])
                
        return True 
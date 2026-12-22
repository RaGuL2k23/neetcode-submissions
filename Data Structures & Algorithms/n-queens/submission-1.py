class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        
        result = [] 
        rows = set()
        cols = set()
        posDig = OffDig = set()
        negDig = MainDig= set()

        board = [   ['.']*n for _ in range(n) ] 
        def backtrack(row , board):
            if row == n :
                result.append([''.join(arr) for arr in board])
                return 
            for col in range(n):
                pos = (row,col)
                if row in rows or col in cols or row - col in MainDig or \
                row + col in OffDig :
                    continue 
                rows.add(row)
                cols.add(col)
                posDig.add(row+col)
                negDig.add(row-col)

                board[row][col] = 'Q'

                backtrack(row+1,board)
                rows.remove(row)
                cols.remove(col)
                posDig.remove(row+col)
                negDig.remove(row-col)

                board[row][col] = '.'
        backtrack(0,board)
        return result
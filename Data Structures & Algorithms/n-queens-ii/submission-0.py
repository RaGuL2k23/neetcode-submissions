class Solution:
    def totalNQueens(self, n: int) -> int: 
        
        self.result = 0
        rows = set()
        cols = set()
        posDig = OffDig = set()
        negDig = MainDig= set()

        board = [   ['.']*n for _ in range(n) ] 
        def backtrack(row , board):
            if row == n :
                self.result += 1
                return 
            
            for col in range(n):
                if row in rows or col in cols or row + col in posDig or \
                row - col in negDig :
                    continue
                rows.add(row)
                cols.add(col)
                posDig.add(row+col)
                negDig.add(row-col)

                board[row][col] = 'Q'
                backtrack(row+1, board)

                rows.remove(row)
                cols.remove(col)
                posDig.remove(row+col)
                negDig.remove(row-col)

                board[row][col] = '.'
        backtrack(0,board)
        return self.result

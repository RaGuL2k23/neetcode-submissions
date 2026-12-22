class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        #check these for queen placing 
        #concepts +ve diagnl , -ve dignl and cols and rows 
        # run on trueness style

        res = []
        
        cols = set()
        posDig = set()
        negDig = set()

        board = [['.'] *n for _ in range(n)]

        def backtrack(r ):
            if r == n:
                res.append([''.join(row) for row in board])
                return 
            
            # for every full for range  iteration one valid/invalid board is verified/made/found
            for c in range(n): #expolore possible columns to place the queen
                if (c in cols or (r+c) in posDig or (r-c) in negDig):
                    continue
                cols.add(c)
                posDig.add((r + c))
                negDig.add((r - c)) 


                board[r][c] = 'Q'
                # try next row 
                backtrack(r+1)
                # cleanup code 
                board[r][c] = '.'
                cols.remove(c)
                posDig.remove((r + c))
                negDig.remove((r - c))

        backtrack(0)
        return res 









class Solution:
    def solve(self, board: List[List[str]]) -> None:
        """
        Do not return anything, modify board in-place instead.
        """
        row ,  col = len(board) , len(board[0])
        visit = set()
        directions = [(0,1), (1,0) , (-1,0) , (0, -1)]
        def dfs(r,c):# find neighboring O's and mark them 
            if r < 0 or c < 0 or r >= row or c >= col or (r,c) in visit or board[r][c] != "O":
                return 

            board[r][c]  = '#'
            # visit.add((r,c))
            for dr , dc in directions:
                dr += r ; dc += c 
                dfs(dr,dc)

        # search for border O's 
        for r in range(row):
            if board[r][0] == "O":
                dfs(r , 0 )
            if board[r][col - 1] == "O":
                dfs(r , col -1 )
        for c in range(col):
            if board[row -1 ][c] == "O":
                dfs(row -1 , c)
            if board[0][c] == "O":
                dfs( 0 , c )
        
        # normal marking ups no brainer 
        for r in range(row):
            for c in range(col):
                if board[r][c] == 'O':
                    board[r][c] = 'X'
        for r in range(row):
            for c in range(col):
                if board[r][c] == '#':
                    board[r][c] = 'O'
        
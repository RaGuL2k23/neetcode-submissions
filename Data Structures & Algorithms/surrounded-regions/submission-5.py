class Solution:
    def solve(self, board: List[List[str]]) -> None:
         

        rows  , cols = len(board) , len(board[0])

        o_pos = []  

        for i in range(rows):             
            if board[i][0] == 'O':
                o_pos.append((i,0))
            if board[i][cols-1] == 'O':
                o_pos.append((i,cols-1))
        for i in range(cols):             
            if board[0][i] == 'O':
                o_pos.append((0,i))
            if board[rows-1][i] == 'O':
                o_pos.append((rows-1 , i))

        dir = [(0,1) , (0,-1) , (1,0) , (-1,0)]
        visited =  set()

        

        def dfs(row,col):   
            if (row,col) in visited:
                return 
            board[row][col] = '#'
            visited.add((row,col))
            for r , c in dir :
                dr = r + row ; dc = c + col ; 

                if (dr , dc) in visited or dr < 0 or dr >= rows or \
                 dc < 0 or dc >= cols  or board[dr][dc] == 'X':
                    continue 
                dfs(dr,dc)
 
                
            return False 
        for r,c in o_pos: 
            dfs(r,c)
        for i in range(rows):
            for j in range(cols):
                if board[i][j] == 'O':
                    board[i][j] = 'X'
        for i in range(rows):
            for j in range(cols):
                if board[i][j] == '#':
                    board[i][j] = 'O'



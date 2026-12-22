class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        
        dir = [(1,0) , (-1,0) , (0,1) , (0,-1)]

        row,col = len(board) , len(board[0])
        visited = set()
        def rec(r,c,i):
            if word[i] != board[r][c]:
                return False 
            # print(word[i] , r , c , i )
            if i == len(word)-1:
                return True 
            visited.add((r,c))
            
            for dr , dc in dir :
                dr += r 
                dc += c 

                if dr < 0 or dr >= row or dc < 0 or dc >= col \
                or board[dr][dc] != word[i+1] or (dr,dc) in visited:
                    continue 
                # print( word[i],dr ,dc  ,i+1)
                res = rec(dr,dc,i+1)
                if res:
                    return res
            visited.remove((r,c)) 
            return False 
        for i in range(row):
            for j in range(col):
                if rec(i,j,0):
                    return True 
        return False 
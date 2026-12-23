class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        

        rows , cols = len(board) , len(board[0])
        directions = [(0,1),(1,0) , (0,-1),(-1,0)]
        
        n = len(word)
        visited = set()
        def rec(r,c,i):
            if i == n :
                return True 

            if (r,c) in visited:
                return 
            
            visited.add((r,c))

            for dr , dc in directions:
                nr,nc = dr+r ,dc+c 

                if nr < 0 or nc < 0 or nr >= rows or nc >= cols or (nr,nc) in visited or word[i] != board[nr][nc]:
                    continue 
                res = rec(nr,nc,i+1)
                if res:
                    return True 
            visited.remove((r,c))

        
        for i in range(rows):
            for j in range(cols):
                if board[i][j] == word[0]:
                    res = rec(i,j,1)
                    if res:
                        return True 
        return False 
